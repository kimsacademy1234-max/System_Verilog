# UART Loopback + ASCII Command Decoder 검증 명세서

| 항목 | 내용 |
|---|---|
| 대상 DUT | `uart_loopback_top` (UART RX → FIFO → ASCII 디코더 / TX 에코) |
| 검증 방법론 | UVM 1.2 (Synopsys VCS W-2024.09-SP1, Verdi W-2024.09-SP2) |
| TB 파일 | `sim/tb_uart.sv`, `sim/uart_package.sv` |
| 관련 문서 | `sim/plan.md` (시퀀스 설계 메모), `sim/troubleshooting.md` (이슈 기록) |
| 작성일 | 2026-11-29 (cg_err 추가 반영) |

---

## 1. 검증 목표

| # | 목표 | 확인 방법 |
|---|---|---|
| G1 | RX 로 들어온 바이트가 **손실·변형 없이 TX 로 에코**된다 | 스코어보드 loopback 비교 (rx 바이트 큐 vs tx 바이트) |
| G2 | 형식이 맞는 명령에 대해 **handshake + 해당 명령 신호 1개**가 같은 클럭에 1 클럭 펄스로 나온다 | 스코어보드 명령 판독 (`command_pass`) |
| G3 | 형식이 틀린 명령에 대해 **error 펄스**가 나오고 handshake / 명령 신호는 나오지 않는다 | 스코어보드 명령 판독 (`command_error_pass`) |
| G4 | 프레임 사이 간격(interval) 0 ~ 65 단위, 연속 전송(burst) 에서도 G1 ~ G3 이 유지된다 | interval 커버리지 + burst 테스트 |
| G5 | 보드레이트 오차(±0 ~ 10 %, 1 % 간격) 에서의 동작을 확인한다 | fast / slow 시퀀스 (`baud_pct` 랜덤) |

### 범위
- **포함** : UART 프레임 수신/송신, RX/TX FIFO 경유 에코, ASCII 명령 디코딩 6 종, 형식 오류 9 종, 프레임 간격, 보드레이트 오차
- **제외** : FIFO full / overflow 시나리오 (현재 자극으로는 발생하지 않음), 리셋 도중 동작, parity / 2 stop bit (DUT 미지원)

---

## 2. DUT 개요

```
          i_rx                                                   o_tx
  ──────▶ uart_rx ──▶ FIFO_RX ──┬──▶ UART_ASCII_DECODER ──▶ o_handshake, o_error,
          (16x)      (depth 4)  │                            o_get / o_set / o_btn /
                                │                            o_mode / o_auto / o_off_set
                                └──▶ FIFO_TX ──▶ uart_tx ──────────────────────▶
                                     (depth 4)
```

| 파라미터 | 값 |
|---|---|
| 시스템 클럭 | 100 MHz (TB `always #5`) |
| 보드레이트 | 9600 bps, 16x 오버샘플링 (`b_tick_gen`, TICK_FRQ = 9600 × 16) |
| 1 bit 시간 (`BAUD_TIME`) | 104,160 ns (≈ 104.16 µs) |
| 프레임 | start 1 + data 8 (LSB first) + stop 1 = 10 bit ≈ 1.04 ms |
| FIFO 깊이 | RX 4, TX 4 |

### 디코더 명령 규격
형식 : **`"/"` + 명령어 + `" "` + (CR 또는 LF)**

| 명령 | 출력 |
|---|---|
| `/get ` | `o_get` |
| `/set ` | `o_set` |
| `/btn ` | `o_btn` |
| `/mod ` | `o_mode` |
| `/auto ` | `o_auto` |
| `/off ` | `o_off_set` |

- 성공 : `o_handshake` 와 명령 신호가 **같은 클럭에 1 클럭 펄스**
- 실패 : 형식이 틀리면 `o_error` 1 클럭 펄스 후 IDLE (틀린 글자가 `/` 면 바로 새 명령 시작)
- IDLE 에서 `/` 가 아닌 글자는 **무시** (error 없음)
- CR+LF 둘 다 오면 CR 에서 handshake, LF 는 IDLE 에서 무시 → handshake 1 번

---

## 3. 검증 환경 구조

```
 base_uart_test
 └── uart_env
     ├── agt_rx (uart_agent_rx)
     │   ├── sqr ◀── base_uart_seq (및 자식 시퀀스)
     │   ├── drv  (uart_driver)      ──▶ i_rx 구동
     │   └── mon_rx (uart_rx_monitor) ── i_rx 샘플 ──┐
     ├── agt_tx (uart_agent_tx)                        │
     │   └── mon_tx (uart_tx_monitor) ── o_tx 샘플 ──┤
     ├── agt_cmd (uart_agent_cmd)                      │
     │   └── mon_cmd (uart_cmd_monitor) ─ 디코더 출력 ┤
     ├── scb (uart_scb)   ◀── imp_rx / imp_tx / imp_cmd ┤
     └── cov (uart_cov)   ◀── imp_rx / imp_tx / imp_cmd ┘   (analysis port 1:N)
```

| 컴포넌트 | 역할 |
|---|---|
| `uart_driver` | item 1 개 = UART 프레임 1 개. `interval × 10 clk` idle 후 프레임 전송, `kind`(방향) 와 `baud_pct`(크기) 에 따라 비트 폭 ±`baud_pct` % |
| `uart_rx_monitor` | `i_rx` start bit 하강 감지 → 비트 중앙 샘플 → `rx_data` + 프레임 간격(`check_interval`) 측정 |
| `uart_tx_monitor` | `uart_rx_monitor` 상속, `o_tx` 샘플 → `tx_data` |
| `uart_cmd_monitor` | 매 `negedge clk` 에서 `handshake \|\| error` 이면 디코더 출력 8 개를 담아 write |
| `uart_scb` | loopback 비교 + 명령 판독 (§5) |
| `uart_cov` | 기능 커버리지 5 그룹 (§6) |

### 트랜잭션 `uart_seq_item` (1 byte 단위)
| 필드 | 설명 |
|---|---|
| `rand rx_data[7:0]` | 보낼 바이트 |
| `rand interval[7:0]` | 프레임 앞 idle 길이, 0 ~ 65 (1 단위 = 10 clk = 100 ns) |
| `rand kind` | `FASTER` / `NORMAL` / `SLOWER` (보드레이트 오차) |
| `rand baud_pct` | 오차 크기 0 ~ 10 % (1 % 간격, NORMAL 이면 0) |
| `tx_data` | mon_tx 가 채움 |
| `check_interval` | mon_rx 가 측정한 간격 (첫 프레임 = -1) |
| `handshake, error, get, set, btn, mode, auto, off_set` | mon_cmd 가 채움 |

> item 을 1 byte 로 둔 이유 : driver / 모니터 / loopback 스코어보드를 명령 형식과 무관하게 유지하기 위함.
> 명령 단위 정보(명령어, 공백, CR/LF, 에러 종류)는 시퀀스가 갖는다.

---

## 4. 자극 (Stimulus)

### 4.1 명령 생성 (`base_uart_seq`)
명령 1 개를 랜덤으로 정한 뒤 바이트 큐(`cmd_bytes`)로 만들어 1 byte 씩 전송, `CMD_NUM` 회 반복.

| 필드 | 값 / 분포 |
|---|---|
| `cmd` | 6 종 균등 |
| `space_en` | 1 → `" "`, 0 → `""` (공백 누락) |
| `term` | CR 40 / LF 40 / CRLF 20 (`ERR_TERM_MISS` 일 때만 NONE) |
| `err_kind` | 정상 70 % / 오류 9 종 합쳐서 30 % |

### 4.2 형식 오류 9 종
| err_kind | 예시 | DUT 기대 동작 |
|---|---|---|
| `ERR_NONE` | `/get \r` | handshake + get |
| `ERR_NO_SLASH` | `get \r` | **출력 없음** (IDLE 무시) |
| `ERR_CHAR_MISS` | `/gt \r` | error |
| `ERR_CHAR_EXTRA` | `/gext \r` | error |
| `ERR_TYPO` | `/gxt \r` | error |
| `ERR_UPPER` | `/gEt \r` | error |
| `ERR_SPACE_MISS` | `/get\r` | error |
| `ERR_SPACE_EXTRA` | `/get  \r` | error |
| `ERR_TERM_MISS` | `/get ` → 다음 `/` | error 1 번, 다음 명령은 정상 |
| `ERR_GARBAGE` | 랜덤 1 ~ 7 byte | 스코어보드가 판정 |

제약 설계 포인트
- TYPO / EXTRA 에는 **어떤 명령어에도 안 쓰이는 소문자**(c h i j k l p q r v w x y z)만 사용 → 우연히 다른 유효 명령이 되지 않음
- 마지막 명령에는 `ERR_TERM_MISS`, `ERR_GARBAGE` 금지 → 다음 명령이 없으면 DUT 출력이 정해지지 않기 때문

### 4.3 시퀀스 종류 (`item_random()` 오버라이드로 바이트 속성만 변경)
| 시퀀스 | 바이트 속성 |
|---|---|
| `base_uart_seq` | `kind = NORMAL`, interval 0 ~ 65 랜덤 |
| `uart_fast_seq` | `kind = FASTER`, `baud_pct` 0 ~ 10 % 랜덤 (비트 폭 −`baud_pct` %) |
| `uart_slow_seq` | `kind = SLOWER`, `baud_pct` 0 ~ 10 % 랜덤 (비트 폭 +`baud_pct` %) |
| `uart_burst_seq` | `kind = NORMAL`, `interval = 0` (연속 전송) |

---

## 5. 체크 기준 (Scoreboard `uart_scb`)

### 5.1 Loopback (G1)
- `write_rx` : rx 바이트를 기대 큐에 `push_back`
- `write_tx` : `pop_front` 한 기대값과 `tx_data` 비교 → `pass_cnt` / `fail_cnt`
- 기대 큐가 비어 있는데 tx 가 오면 fail (`unexpected tx`)
- `check_phase` : 시뮬 종료 시 기대 큐에 남은 바이트 = rx 로 들어갔는데 tx 로 안 나온 바이트 → error
- 테스트 종료 전 `BAUD_TIME × 10 × 2` (프레임 2 개) drain 대기

### 5.2 명령 판독 (G2, G3)
- `write_rx` : `/` 가 오면 명령 큐를 새로 시작, 이후 바이트 저장
- `write_cmd` (디코더 출력 이벤트마다) : **기대값은 DUT 출력이 아니라 rx 큐로만 결정**
  - 큐 = `"/" + 명령어 + " " + (CR|LF)` 이면 → valid, 정답표(`CMD_GOLDEN`)에서 기대 명령 결정
  - 판독 후 큐 비움

| 큐 (입력) | DUT 출력 | 분류 |
|---|---|---|
| valid | handshake + 기대 명령 신호만 1 | `command_pass` |
| invalid | error 만 1 (handshake, 명령 신호 0) | `command_error_pass` |
| 그 외 | (valid 인데 error, invalid 인데 handshake, 다른 명령 신호 …) | `command_fail` + `uvm_error` |

### 5.3 타이밍 근거
- mon_rx 는 stop bit 중앙(9.5 bit)에서 write, DUT 디코더는 RX FIFO 에서 꺼낸 직후 판단 → **rx 바이트가 handshake 보다 몇 클럭 먼저** 스코어보드에 도착 → 판독 시점에 큐에 CR/LF 까지 들어 있음
- mon_tx 기준으로 모으면 1 프레임(≈1 ms) 이상 늦어서 판독 불가 → 명령 큐는 반드시 mon_rx 기준

### 5.4 테스트 PASS 조건
`loopback fail == 0` **AND** `rx 바이트 수 == tx 바이트 수` **AND** `command_fail == 0`

---

## 6. 기능 커버리지 (`uart_cov`)

| covergroup | 소스 | coverpoint / cross | 목표 |
|---|---|---|---|
| `cg_interval` | mon_rx | 프레임 간격 0 ~ 65 (값마다 bin, 66 개) | 100 % |
| `cg_byte` | mon_rx, mon_tx | `/`, CR, LF, 공백, 소문자, 대문자, 숫자 | 숫자 bin 제외 100 % |
| `cg_out` | mon_cmd | 명령별 handshake 6 종, error | 100 % |
| `cg_cmd` | rx 큐 + mon_cmd | valid/invalid × handshake/error (`x_valid_result`), 명령 6 종, 공백 개수 0/1/2+, 종단 CR/LF, 명령 × 종단 (`x_cmd_term`) | 100 % |
| `cg_err` | rx 바이트 열 (`classify_cmd`) + mon_cmd | 관측한 오류 종류 10 종 (`cp_kind`), DUT 결과 없음/handshake/error (`cp_res`), 종류 × 결과 (`x_kind_res`) | 100 % |

- `x_valid_result` 의 반대 조합(valid → error, invalid → handshake)은 DUT 버그이므로 `ignore_bins` (스코어보드가 fail 로 잡음)
- `report_phase` 에서 그룹별 커버리지 % + 오류 종류별 관측 횟수 출력, 상세는 `simv.vdb` (Verdi / urg)

### 6.1 `cg_err` : 오류 종류를 rx 바이트로 다시 분류
시퀀스가 정한 `err_kind` 를 넘겨받지 않고, **DUT 가 실제로 받은 바이트 열**로 오류 종류를 분류한다 (관측 기반).

**분류 함수 `classify_cmd()`** (`uart_package.sv`, scoreboard 에서도 재사용 가능)
1. 앞의 `/` 와 끝의 CR/LF 를 떼고, 끝의 공백 개수를 센다
2. 남은 글자를 정답 명령어(`CMD_GOLDEN`)와 비교

| 남은 글자 vs 정답 | 공백 / 종단 | 분류 |
|---|---|---|
| 일치 | 공백 1 + 종단 | `ERR_NONE` |
| 일치 | 공백 0 | `ERR_SPACE_MISS` |
| 일치 | 공백 2 + | `ERR_SPACE_EXTRA` |
| 일치 | 공백 1, 종단 없이 다음 `/` | `ERR_TERM_MISS` |
| 일치 | `/` 없음 | `ERR_NO_SLASH` |
| 길이 같고 1 글자 다름 (대소문자만 다름) | 공백 1 + 종단 | `ERR_UPPER` |
| 길이 같고 1 글자 다름 | 공백 1 + 종단 | `ERR_TYPO` |
| 1 글자 많음 (1 개 빼면 일치) | 공백 1 + 종단 | `ERR_CHAR_EXTRA` |
| 1 글자 적음 (1 개 넣으면 일치) | 공백 1 + 종단 | `ERR_CHAR_MISS` |
| 그 외 | | `ERR_GARBAGE` |

**수집 시점** : error 가 나는 순간의 큐는 "첫 번째로 틀린 글자" 까지만 있어서 TYPO / EXTRA / MISS 를 구분할 수 없다 (`/gxt` → `/gx`, `/gext` → `/gex`).
그래서 error 가 나도 **명령이 끝날 때까지** 모은 뒤 분류한다.
- 명령 = `/` 부터 CR/LF(포함) 또는 다음 `/` 직전까지
- `/` 밖에서 들어온 바이트는 따로 모아서 CR/LF 에서 `ERR_NO_SLASH` / `ERR_GARBAGE` 판별 (CRLF 의 LF 는 무시)
- 끝난 명령은 바로 샘플하지 않고 **대기(pend)** → DUT 출력은 몇 clk 뒤에 오므로 **다음 rx 바이트가 올 때** 결과와 함께 확정
  - `/get \r` : CR 에서 대기 → handshake 가 대기 명령에 붙음 → 다음 바이트에서 sample
  - `/get ` → `/` : 다음 `/` 에서 대기 → 그 `/` 때문에 난 error 가 대기 명령에 붙음 (`ERR_TERM_MISS` → error)
- 시뮬 끝에 남은 명령은 `extract_phase` 에서 확정

**`x_kind_res` 목표 조합** (그 외 조합은 DUT 버그 또는 `ERR_GARBAGE` → `ignore_bins`)

| 오류 종류 | 기대 DUT 결과 |
|---|---|
| `ERR_NONE` | handshake |
| `ERR_NO_SLASH` | 출력 없음 |
| `ERR_CHAR_MISS` ~ `ERR_TERM_MISS` (7 종) | error |

- `-l m` 이상에서 명령마다 `[COV_ERR] ERR_TYPO rx = "/gxt<sp>\r" -> error` 형식으로 분류 결과 출력
- ⚠ 분류 결과와 시퀀스 `err_kind` 의 일치 여부는 **아직 실행으로 검증 전** (§9 #12)

---

## 7. 테스트 목록

| 테스트 | 시퀀스 | 목적 | 상태 |
|---|---|---|---|
| `base_uart_test` | `base_uart_seq` | 정상 속도, 랜덤 간격, 명령 + 오류 9 종 (G1 ~ G4) | ✅ 구현 |
| `uart_burst_test` | `uart_burst_seq` | 간격 0 연속 전송 (G4) | ✅ 구현 |
| `uart_fast_test` | `uart_fast_seq` | 보드레이트 +0 ~ 10 % 랜덤 (G5) | ✅ 구현 |
| `uart_slow_test` | `uart_slow_seq` | 보드레이트 −0 ~ 10 % 랜덤 (G5) | ⬜ 시퀀스만 있음, 테스트 클래스 없음 |

---

## 8. 현재 결과 (2026-11-29, seed 1, `CMD_NUM = 5`, 오차 고정 5 % 시점)

> 이 결과 이후 보드레이트 오차가 고정 `BAUD_PERCENT = 5` → seq_item 의 `rand baud_pct` (0 ~ 10 %, 1 % 간격) 로 바뀜. fast 결과는 재실행 필요.

| 테스트 | Loopback | 명령 판독 | 결과 |
|---|---|---|---|
| `base_uart_test` | 33 / 33 pass | judged 5 : pass 4, error_pass 1, fail 0 | **PASSED** |
| `uart_burst_test` | 31 / 31 pass | judged 4 : pass 4, error_pass 0, fail 0 | **PASSED** |
| `uart_fast_test` | **fail 31** / tx 32 (rx 33) | judged 1 : error_pass 1 | **FAILED** |

| 커버리지 | base | burst | fast |
|---|---|---|---|
| `cg_interval` | 39.39 % | 1.52 % | 0.00 % |
| `cg_byte` | 71.43 % | 71.43 % | 85.71 % |
| `cg_out` | 75.00 % | 33.33 % | 50.00 % |
| `cg_cmd` | 77.38 % | 54.76 % | 26.19 % |
| `x_valid_result` | 100.00 % | 50.00 % | 50.00 % |
| `x_cmd_term` | 25.00 % | 33.33 % | 0.00 % |
| `cg_err` | 미측정 | 미측정 | 미측정 |

> `cg_err` 는 이 결과 이후에 추가되어 아직 수치 없음 (컴파일만 확인).

### 결과 해석
- **base / burst** : 체크 기준상 오류 없음. 커버리지가 낮은 것은 `CMD_NUM = 5` 로 자극 수가 적기 때문 (명령 5 개 ≈ 33 byte)
- **burst** 의 `cg_interval` 1.52 % 는 정상 (interval 이 항상 0 → 66 bin 중 1 개)
- **fast (+5 %)** : loopback 에서 비트 7 이 뒤집히는 실패 다수 (예 : exp `62` → act `e2`, exp `74` → act `b4`)
  - 5 % 빠른 프레임은 9 비트째(bit 7) 중앙 샘플 시점에 이미 stop bit 에 가까워짐 (8.5 bit 샘플 vs 송신 bit 7 종료 ≈ 8.55 bit)
  - TB 모니터(이상적인 중앙 샘플)는 원래 값을 읽고, DUT `uart_rx` 는 start bit 동기화 지연(최대 1 tick = 1/16 bit)만큼 늦게 샘플해서 stop bit(1)를 읽는 것으로 **추정**
  - → 5 % 는 DUT 수신 허용 오차의 경계값. **허용 오차 사양을 정한 뒤 기대 결과(PASS / 에러 검출)를 결정해야 함** (§9)

---

## 9. 알려진 제약 · 남은 작업

| # | 항목 | 내용 | 조치 |
|---|---|---|---|
| 1 | 보드레이트 허용 오차 사양 | +5 % 에서 bit 7 오류. DUT 가 몇 % 까지 받아야 하는지 사양 미정 | 사양 결정 → fast/slow 테스트 기대값 정의. `baud_pct` 가 0 ~ 10 % 랜덤이므로 **% 별 pass/fail 집계** 필요 (모니터는 `baud_pct` 를 볼 수 없음 → driver 쪽 정보 전달 경로 필요) |
| 2 | fast/slow 에서 기대값 | mon_rx 가 정상 속도 타이밍으로 샘플 → 깨진 프레임은 기대값 자체가 틀어질 수 있음 | 기대값을 driver 가 보낸 값(시퀀스 측)으로 받는 경로 검토 |
| 3 | interval 측정 | 프레임 길이를 정상 속도로 가정 → FASTER / SLOWER 에서 값이 맞지 않음 (fast 0 %) | NORMAL 전용으로 명시, 또는 kind 별 프레임 길이 보정 |
| 4 | DUT 출력 누락 검출 | 유효 명령인데 DUT 가 아무 출력도 안 내면 `write_cmd` 가 호출되지 않아 못 잡음 | 새 `/` 수신 시 이전 큐가 완성된 유효 명령이면 fail, `check_phase` 에서도 확인 |
| 5 | `ERR_TERM_MISS` 판독 순서 (**TB 버그, 재현됨**) | `TERM_MISS` 의 error 는 다음 명령의 `/` 때문에 나오는데, scb 는 그 `/` 를 먼저 받아 큐를 새로 시작한 뒤 error 를 판독하고 `delete()` → **다음 명령의 `/` 가 지워져서, 다음 명령이 정상이면 `CMD FAIL`** (DUT 는 정상). `CMD_NUM = 200` base 실행에서 3 건 발생 (`sim/simlog/01_base_test.log`). 다음 명령이 오류 명령이면 결과가 우연히 맞아 숨음. `uart_cov` 의 `cg_cmd` 도 같은 구조 (`cg_err` 는 문제 없음). 상세 : `troubleshooting.md` #2 | `/` 수신 시 이전 큐를 `prev_q` 로 보관하고 다음 error 는 `prev_q` 로 판독, 또는 #13 방식 |
| 6 | `ERR_NO_SLASH` | 출력이 없는 게 정상이라 판독 이벤트 자체가 없음 → 스코어보드 체크에 안 잡힘 | **커버리지는 `cg_err` 로 해결** (관측 + 결과 none 확인). 스코어보드는 `classify_cmd()` 재사용해서 4 번과 같이 처리 |
| 7 | CRLF 커버리지 | `cg_cmd` 는 handshake 시점에 판독 → LF 가 아직 없어 CR 과 CRLF 구분 안 됨 | `cg_err` 처럼 "다음 바이트에서 확정" 방식으로 바꾸면 해결 |
| 8 | 자극 수 | `CMD_NUM = 5` 로 커버리지 목표 미달 | 회귀 시 `CMD_NUM` 200 이상, seed 여러 개 |
| 9 | `cg_interval` bin | 값마다 66 bin → 채우려면 프레임 수가 많이 필요 | 구간 bin (`0`, `1~10`, `11~30`, `31~65`) 검토 |
| 10 | `uart_slow_test` | 시퀀스만 있고 테스트 클래스 없음 (패키지 주석에는 목록에 있음) | 테스트 클래스 추가 |
| 11 | FIFO full | 현재 자극으로는 FIFO 가 가득 차지 않음 | TX 를 막거나 burst 길이를 늘린 시나리오 |
| 12 | `cg_err` 분류 검증 | `classify_cmd()` 결과가 시퀀스 `err_kind` 와 같은지 미검증 | `CMD_NUM` 100+ 로 `-l m` 실행 → `[SEQ]` 와 `[COV_ERR]` 순서 비교 (`ERR_GARBAGE` 는 달라질 수 있음) |
| 13 | 스코어보드 통합 | 명령 판독은 아직 error/handshake 시점 방식 | `classify_cmd()` + 대기 방식으로 바꾸면 #4, #5, #6 동시 해결 |

---

## 10. 실행 방법

시뮬레이션 폴더(`02_uart_loop_back/`)에서 실행.

```bash
run                                   # 컴파일 (소스 수정 후 항상 먼저)
sim -n base_uart_test -l l            # 실행 (-l : n/l/m/h/f/d, -s : seed)
sim -n uart_burst_test -l n -s 7

clog SEQ MON_RX MON_CMD SCB_CMD       # 로그에서 ID 별로 골라 색칠
clog SEQ COV_ERR                      # 생성한 오류 종류 vs 관측 분류 (-l m 필요)
grep "\[SCB_CMD\]" sim.log            # 명령 판독 결과만
wave                                  # 파형(nWave)만 열기
verdi                                 # 소스 + 파형 (커버리지 : simv.vdb)
```

### 로그 ID
| ID | 내용 |
|---|---|
| `SEQ` | 명령 1 개 생성 (`[CMD n/N] CMD_GET ERR_NONE : "/get<sp>\r"`) |
| `DRV` | 보낸 바이트 / interval / kind |
| `MON_RX` / `MON_TX` | 받은 바이트 (+ 측정 interval) |
| `MON_CMD` | DUT 디코더 출력 |
| `SCB_CMD` | 명령 판독 결과 (PASS / ERROR_PASS / CMD FAIL) |
| `SCB_LOOP` | loopback 비교 (pass 는 UVM_MEDIUM) |
| `COV_ERR` | 명령별 오류 종류 분류 결과 (UVM_MEDIUM) |

로그 시간 단위 : µs (`$timeformat(-6, 3, " us", 0)`)
