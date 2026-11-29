# 명령어 시퀀스 계획

> 목표 : 1 byte 랜덤 대신 **"/명령어 + 공백 + CR/LF" 형식의 바이트 열**을 보내서
> 디코더 출력(`handshake` / `get` ~ `auto` / `error`)까지 검증한다.
> 기존 loopback 검증(rx == tx)은 그대로 유지.

---

## 1. 패턴 정의

명령 1개 = `[/명령어]` + `[space]` + `[CR/LF]`, 각 필드를 랜덤으로 고른다.

| 필드 | byte | random | 경우의 수 | 값 / 비고 |
|---|---|---|---|---|
| /명령어 | 4~5 byte | o | 6 | `/get` `/set` `/btn` `/mod` `/off` (4 byte), `/auto` (5 byte) |
| space | 0~1 byte | o | 2 | `space_en = 1` → `" "` 1개 / `space_en = 0` → 생략 (에러 케이스) |
| CR/LF | 0~2 byte | o | 4 | `NONE`(생략) / `CR` / `LF` / `CRLF`(둘 다) |
| 형식 오류 | 1~7 byte | o | 아래 표 | 정상 명령을 만든 뒤 일부러 망가뜨림 |

### 형식 오류 종류 (기존 "/누락, 초과" 정리)

정상 문자열(`"/get \r"` 등)을 먼저 만들고, `err_kind` 에 따라 한 군데를 망가뜨린다.

| err_kind | 예시 | DUT 기대 동작 | 비고 |
|---|---|---|---|
| `ERR_NONE` | `/get \r` | handshake + get | 정상 |
| `ERR_NO_SLASH` | `get \r` | **아무것도 안 나옴** | IDLE 은 `/` 아닌 글자를 무시함 (error 도 안 남) |
| `ERR_CHAR_MISS` | `/gt \r` | error | 명령어 글자 1개 삭제 |
| `ERR_CHAR_EXTRA` | `/gett \r` | error | 명령어 글자 1개 추가 |
| `ERR_TYPO` | `/gxt \r` | error | 명령어 글자 1개를 다른 글자로 |
| `ERR_UPPER` | `/GET \r` | error | 대소문자 구분 |
| `ERR_SPACE_MISS` | `/get\r` | error | `space_en = 0` 과 같음 |
| `ERR_SPACE_EXTRA` | `/get  \r` | error | 공백 2개 |
| `ERR_TERM_MISS` | `/get ` → 다음 `/` | error 1번, **다음 명령은 정상** | SPACE 에서 `/` 받으면 error 후 바로 SLASH 로 감 |
| `ERR_GARBAGE` | 랜덤 1~7 byte | 참조 모델로 판단 | 완전 랜덤 |

> `CRLF` 는 에러가 아님 : CR 에서 handshake, 뒤의 LF 는 IDLE 에서 무시 → handshake 1번.

### 분포 (초안)

- `err_kind` : `ERR_NONE` 70% / 나머지 30% 고르게
- `term` : `CR` 40 / `LF` 40 / `CRLF` 20 (에러 케이스가 아닐 때)
- 명령어 : 6개 균등
- 바이트 사이 `interval` : 기존 constraint 그대로 (0 이면 연속 전송)

---

## 2. 구조 방향

### 결정 : item 은 **1 byte 그대로**, 시퀀스가 명령 문자열을 만들어 byte 단위로 쪼개서 보냄

| | A안 : item = 1 byte (채택) | B안 : item = 명령 전체 (byte 배열) |
|---|---|---|
| driver | 수정 없음 | frame 여러 개 보내도록 수정 |
| mon_rx / mon_tx / loopback scb | 수정 없음 | 수정 없음 (모니터는 원래 byte 단위) |
| 시퀀스 | 명령 → byte 큐 만들어서 반복 전송 | 큐를 item 에 담아 1번 전송 |
| 장점 | 기존 테스트 전부 그대로 동작 | item 하나 = 명령 하나라 로그 보기 쉬움 |

→ 기존 테스트를 안 깨는 A안으로 간다.
→ `uart_seq_item` 에 넣어둔 `space`, `Cr_Lf`, `space_enable`, `crlf_enable` 은 **시퀀스 쪽으로 이동** (item 은 byte 1개만 표현).

---

## 3. 만들 것 (구현 순서)

### Step 1. `uart_package.sv` : enum 추가
```systemverilog
typedef enum {CMD_GET, CMD_SET, CMD_BTN, CMD_MOD, CMD_AUTO, CMD_OFF} cmd_e;
typedef enum {TERM_NONE, TERM_CR, TERM_LF, TERM_CRLF}              term_e;
typedef enum {ERR_NONE, ERR_NO_SLASH, ERR_CHAR_MISS, ERR_CHAR_EXTRA,
              ERR_TYPO, ERR_UPPER, ERR_SPACE_MISS, ERR_SPACE_EXTRA,
              ERR_TERM_MISS, ERR_GARBAGE}                            err_e;
```

### Step 2. `uart_cmd_seq extends base_uart_seq`
- rand 필드 : `cmd`, `space_en`, `term`, `err_kind`
- constraint : 위 분포 / `err_kind == ERR_SPACE_MISS -> space_en == 0` 같은 관계
- `function void build_bytes(ref bit [7:0] q[$])`
  1. `cmd` → 문자열 (`"get"`, `"auto"` …)
  2. `"/"` + 문자열 + (space_en ? `" "` : 없음) + term 바이트들 → 큐
  3. `err_kind` 에 따라 큐 수정 (`delete`, `insert`, 글자 교체, 대문자 변환)
- `task body()`
  ```
  repeat(CMD_NUM) begin
      randomize (this)
      build_bytes(q)
      foreach (q[i]) begin
          item = create
          start_item(item)
          item.randomize() with { rx_data == q[i]; kind == NORMAL; }
          finish_item(item)
      end
  end
  ```
  - item 은 byte 마다 새로 `create` (스코어보드에 같은 핸들이 쌓이는 문제 방지)

### Step 3. 디코더 출력 모니터 `uart_dec_monitor`
- 매 `posedge clk` 에서 `handshake` 또는 `error` 가 1 이면 item 만들어서 `write`
  - 담을 값 : `handshake, error, get, set, btn, mode, auto, off_set`
- tx_monitor 와 별개 (UART 프레임이 아니라 클럭 단위 신호라서 상속 X)
- agent_tx 에 같이 두거나 새 agent

### Step 4. 스코어보드에 참조 모델 추가
- `write_in` (mon_rx 바이트) 을 **TB 쪽 디코더 모델**에 넣어서 기대 이벤트를 큐에 쌓음
- 모델은 RTL 을 베끼지 말고 **스펙 기준 prefix 매칭**으로 작성
  ```
  buf = ""                       // "/" 부터 모은 문자열
  바이트 b 가 들어올 때:
    buf 가 비어 있고 b != "/"   → 무시
    b 가 CR/LF 이고 buf 가 "/xxx " (유효 명령 + 공백) → 기대 이벤트 : handshake + xxx, buf 비움
    buf+b 가 유효 문자열("/get " 등) 중 하나의 앞부분 → buf 에 붙임
    아니면 → 기대 이벤트 : error, buf 비움 (단 b == "/" 면 buf = "/")
  ```
- `write_dec` (디코더 모니터) 가 오면 기대 큐에서 `pop_front` 해서 비교
- `check_phase` : 기대 큐가 남아 있으면 에러 (DUT 가 출력을 안 낸 것)
- `report_phase` : 명령별 handshake 횟수 / error 횟수 출력

### Step 5. 테스트
- `uart_cmd_test extends base_uart_test` : `base_uart_seq` → `uart_cmd_seq` 오버라이드
- 처음엔 `err_kind == ERR_NONE` 만으로 돌려서 정상 경로 확인 → 에러 종류 하나씩 켜기

---

## 4. 확인할 것 / 열린 질문

- [space가 누락된거] `space_enable = 0` 의 의미를 "공백 생략" 으로 해석했음 → 맞는지 확인
- [] `ERR_TERM_MISS` 는 다음 명령과 이어서 봐야 해서, 시퀀스 마지막 명령에는 걸리지 않게 할지
- [] `ERR_GARBAGE` 에 `/` 가 섞이면 기대값이 복잡해짐 → 참조 모델이 처리하니 그대로 둘지
- [ ] 커버리지 : `cmd × term × err_kind` cross 를 covergroup 으로 넣을지
- [ ] 시퀀스 끝 drain time : 마지막 바이트 후 handshake 까지 1~2 clk 이라 기존 `#(BAUD_TIME*10*2)` 로 충분




coverage 항목




















