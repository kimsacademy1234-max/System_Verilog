# Troubleshooting

| # | 날짜 | 증상 | 원인 | 위치 |
|---|---|---|---|---|
| 1 | 2026-11-29 | 시뮬이 멈추고 같은 로그가 무한 반복 | `wait()` 레벨 대기 + 시간 진행 없는 `forever` | `uart_cmd_monitor::run_phase` |
| 2 | 2026-11-29 | `base_uart_test` 에서 정상 명령인데 `CMD FAIL` 3 건 | `ERR_TERM_MISS` 다음 명령의 `/` 를 scb 가 판독 후 지워버림 (TB 버그, DUT 정상) | `uart_scb::write_cmd` / `write_rx` |

---

## 1. `uart_cmd_monitor` 무한 루프 (zero-delay loop)

### 증상
- `sim -n base_uart_test` 실행 후 끝나지 않음
- 시뮬 시간이 첫 handshake 시각(`6217095000 ps`, `/mod` 명령)에서 **더 이상 진행되지 않음**
- 같은 시각에 아래 두 줄이 번갈아 약 **147만 번** 출력 → `sim.log` 413 MB, 약 290만 줄
  ```
  UVM_INFO  ./sim/tb_uart.sv(564) @ 6217095000: uvm_test_top.env.agt_cmd.mon_cmd [uart_cmd_monitor] [DECODER-HAND - uart_cmd_monitor]
  UVM_ERROR ./sim/tb_uart.sv(762) @ 6217095000: uvm_test_top.env.scb [uart_scb] CMD FAIL : rx = "" | exp = error | act = handshake 1, error 0, cmd /mod
  ```

### 원인
```systemverilog
forever begin
    seq_item = uart_seq_item::type_id::create(...);
    wait((uart_vif.handshake)||(uart_vif.error));   // ← 레벨 대기
    ...
    port.write(seq_item);                            // ← 루프 안에 시간 진행 구문 없음
end
```
- `wait(조건)` 은 조건이 **이미 참이면 기다리지 않고 바로 통과**한다 (엣지가 아니라 레벨을 봄)
- DUT 의 `o_handshake` 는 **1 클럭 동안 1** 을 유지하는 펄스
- 루프 안에 `@`, `#` 같은 시간 진행 구문이 없어서, 그 1 클럭이 끝나지 못하고 **같은 시각에서 루프만 무한 반복**
- 결과적으로 시뮬레이터 시간이 멈춤 (zero-delay infinite loop)

### `CMD FAIL : rx = ""` 가 같이 찍힌 이유
- 첫 번째 write 에서 scb 가 판독 후 `cmd_expect_data.delete()` 로 큐를 비움
- 같은 handshake 가 계속 다시 들어오니 이후 판독은 **빈 큐(`rx = ""`)** 로 비교 → 유효 명령 아님 → error 를 기대 → 실제는 handshake → FAIL
- scb 로직 문제가 아니라 **같은 이벤트가 무한히 중복 write** 된 결과

### 해결
클럭 엣지마다 한 번만 샘플링 → 1 클럭 펄스 = write 1 번
```systemverilog
task run_phase(uvm_phase phase);
    uart_seq_item seq_item;
    forever begin
        @(posedge uart_vif.clk);                              // 클럭마다 한 번 (시간 진행)
        if (uart_vif.handshake || uart_vif.error) begin
            seq_item = uart_seq_item::type_id::create("seq_mon_cmd");
            seq_item.handshake = uart_vif.handshake;
            seq_item.error     = uart_vif.error;
            seq_item.get       = uart_vif.get;
            seq_item.mode      = uart_vif.mode;
            seq_item.auto      = uart_vif.auto;
            seq_item.btn       = uart_vif.btn;
            seq_item.off_set   = uart_vif.off_set;
            seq_item.set       = uart_vif.set;
            port.write(seq_item);
        end
    end
endtask
```
- DUT 출력은 `posedge` 에 바뀌는 레지스터 → 같은 `posedge` 에서 읽으면 race 가능
  - 그래도 1 클럭 펄스를 정확히 1 번 잡는 건 동일 (다음 엣지에서 이전 값을 봄)
  - 확실하게 하려면 `@(negedge uart_vif.clk)` 에서 샘플링 (driver 도 negedge 기준)

### 교훈
- `forever` 안에는 **반드시 시간이 진행되는 구문**(`@(posedge clk)`, `#delay`, 엣지 이벤트)이 있어야 한다
- 펄스 신호를 잡을 때 `wait(sig)` 대신 **`@(posedge clk) if (sig)`** 또는 `@(posedge sig)`
  - `wait(sig)` 는 "이미 1 이면 통과" → 루프에서 쓰면 같은 펄스를 계속 다시 잡음
- 로그가 같은 시각(`@ 6217095000`)으로 계속 찍히면 **zero-delay loop** 를 의심

### 확인 방법
```bash
ls -la sim.log                                   # 크기가 비정상적으로 큼
tail -c 1500 sim.log                             # 마지막 로그가 같은 시각 반복인지
grep -c "DECODER-HAND" sim.log                   # 이벤트 횟수가 명령 개수보다 훨씬 많음
```


---

## 2. `ERR_TERM_MISS` 다음 정상 명령이 `CMD FAIL` (스코어보드 판독 순서 버그)

> 상태 : **코드 수정 완료 (방향 1 : `prev_q`), 재실행 확인 필요**
> 로그 : `sim/simlog/01_base_test.log` (`base_uart_test`, `CMD_NUM = 200`, fail 3)
>        루트 `sim.log` (`uart_normal_test`, fail 4 : CMD 78→79, 152→153, 167→168, 190→191 모두 같은 패턴)

### 증상
- loopback 은 1274 / 1274 전부 PASS 인데, 명령 판독에서 `command_fail = 3` → `TEST FAILED`
- 3 건 모두 **정상 명령**인데 스코어보드가 받은 문자열 맨 앞의 `/` 가 빠져 있음
  ```
  CMD FAIL : rx = "mod<sp>\n"   | exp = error | act = handshake 1, error 0, cmd /mod
  CMD FAIL : rx = "auto<sp>\r"  | exp = error | act = handshake 1, error 0, cmd /auto
  CMD FAIL : rx = "auto<sp>\r"  | exp = error | act = handshake 1, error 0, cmd /auto
  ```
- DUT 는 handshake + 올바른 명령 신호를 냄 → **DUT 는 정상**, 스코어보드 기대값이 틀림

### 재현 패턴 (3 건 모두 같음)
| 순서 | 시퀀스 | 내용 |
|---|---|---|
| CMD 9 | `ERR_TERM_MISS` | `"/get<sp>"` (CR/LF 없음) |
| CMD 10 | `ERR_NONE` | `"/mod<sp>\n"` (정상) |

CMD 89 → 90, CMD 131 → 132 도 같은 패턴 (`TERM_MISS` 바로 다음이 정상 명령)

### 원인 (시간 순서)
```
@ 58504 us  [SEQ]      CMD 10 시작  "/mod<sp>\n"
            mon_rx     '/' 수신 → scb.write_rx : 큐 초기화 후 "/" 저장        ← 큐 = "/"
@ 59501 us  [MON_CMD]  err=1   (DUT 가 SPACE 상태에서 '/' 를 받아서 낸 error = CMD 9 의 결과)
            scb.write_cmd : 큐 "/" 로 판독 → ERROR_PASS → 큐 delete()       ← 새 명령의 '/' 가 지워짐
            mon_rx     'm','o','d',' ','\n' 수신                             ← 큐 = "mod<sp>\n"
@ 64722 us  [MON_CMD]  hs=1 mode=1   (DUT 는 '/' 를 새 명령 시작으로 처리했으므로 정상 handshake)
            scb.write_cmd : 큐 "mod<sp>\n" 는 '/' 가 없어서 invalid → error 기대 → CMD FAIL
```
- `TERM_MISS` 의 error 는 **다음 명령의 `/` 때문에** 나온다 (DUT 는 SPACE 상태에서 `/` 를 받으면 error 후 바로 SLASH 로 감)
- 그런데 스코어보드는 그 `/` 를 **먼저** 받아서 큐를 새로 시작한 상태 → error 판독이 새 명령의 큐(`"/"`)로 이뤄지고, 판독 후 `delete()` 로 새 명령의 `/` 까지 지움
- 즉 "이전 명령의 결과" 가 "다음 명령의 시작" 보다 **늦게 도착**하는 경우를 스코어보드가 처리하지 못함

### `TERM_MISS` 가 5 번 나왔는데 fail 은 3 번인 이유
| TERM_MISS | 다음 명령 | 결과 |
|---|---|---|
| CMD 9, 89, 131 | `ERR_NONE` (정상) | **CMD FAIL** (위 원인) |
| CMD 50 | `ERR_CHAR_EXTRA` `"/zoff<sp>\n"` | 큐 `"/"` → ERROR_PASS, 큐 `"z"` → ERROR_PASS : **우연히 통과** (판독 문자열은 틀림) |
| CMD 20 | `ERR_NO_SLASH` `"auto<sp>\r\n"` | 다음 바이트가 `/` 가 아니라 `a` → error 가 `a` 뒤에 나와서 큐 `"/auto<sp>a"` 로 판독 → 정상 통과 |

→ 다음 명령이 오류 명령이면 판독 문자열이 틀려도 결과가 우연히 맞아서 **숨어 있던 버그**

### 같은 구조인 곳
| 위치 | 영향 |
|---|---|
| `uart_scb::write_cmd` | 위 증상 (CMD FAIL) |
| `uart_cov::write_cmd` (`cg_cmd` 용 `cmd_q`) | 같은 순서로 `/` 를 지움 → `cg_cmd` 샘플 값이 틀어짐 (에러는 안 남) |
| `uart_cov` 의 `cg_err` | **문제 없음** : 끝난 명령을 대기(pend) 시켰다가 다음 바이트에서 확정하는 방식이라 `"/get<sp>" -> error` 로 올바르게 분류됨 (`[COV_ERR]` 로그 확인) |

### 적용한 수정 (`tb_uart.sv`)
| 위치 | 변경 |
|---|---|
| `uart_scb::write_rx` | `/` 가 왔을 때 큐가 `/` 로 시작하고 CR/LF 로 안 끝났으면 `cmd_prev_q` 로 옮겨 둠 (새 큐는 `/` 부터) |
| `uart_scb::write_cmd` | `cmd_prev_q` 가 있고 error 면 → `cmd_prev_q` 로 판정, **새 명령 큐는 지우지 않음** |
| `uart_scb::write_rx` (앞부분) | `/` 다음 바이트까지 error 가 안 왔으면 `CMD FAIL : exp = error | act = no output` (종단 없는 명령에 DUT 가 error 누락) |
| `uart_cov::write_rx / write_cmd` | `cg_cmd` 용 `cmd_q` 에 같은 규칙 적용 |

근거 : 디코더는 IDLE 이 아닌 모든 상태에서 `/` 를 받으면 `bad` → error 후 SLASH (`02_UART_ASCII_DECODER.sv` `if(bad)`) → 종단 없는 명령은 다음 `/` 에서 반드시 error

### 해결 방향 (검토한 안)
1. **이전 큐 보관 (`prev_q`)** : `/` 가 왔을 때 큐가 비어 있지 않으면 `prev_q` 로 옮겨 두고, 다음 error 는 `prev_q` 로 판독 → 새 명령 큐는 그대로 유지
2. **`cg_err` 방식으로 통일** : 명령을 `/` ~ CR/LF(또는 다음 `/`) 단위로 끊어 대기시키고, 다음 바이트가 올 때 DUT 결과와 함께 판정 (`classify_cmd()` 재사용). 출력 누락 / `ERR_NO_SLASH` 검출도 같이 해결됨

### 교훈
- 판정 기준은 맞아도 **이벤트 도착 순서**(입력 바이트 vs DUT 출력)가 뒤집히는 경우를 따져봐야 한다
- 오류 명령끼리 이어지면 결과가 우연히 맞아서 버그가 숨는다 → 정상 명령이 바로 뒤에 올 때 드러남
- `CMD_NUM` 을 5 → 200 으로 늘린 뒤에야 재현됨 (자극 수가 적으면 이런 조합이 안 나옴)

### 확인 방법
```bash
grep -n "CMD FAIL" sim.log
# 각 FAIL 직전 명령이 ERR_TERM_MISS 인지 확인
grep -E "\[SEQ\]|\[SCB_CMD\]|\[MON_CMD\]" sim.log | grep -B 4 "CMD FAIL"
```
