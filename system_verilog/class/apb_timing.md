# APB 타이밍 다이어그램 핵심 정리 (한눈에 보기)

> **복잡한 스펙 다 버리고 딱 3줄만 기억하면 끝!**
> 1. **1박자 (`T1`, SETUP)** : `PSEL = 1, PENABLE = 0` — 주소(`PADDR`)·방향(`PWRITE`) 세팅 (**무조건 1클럭**)
> 2. **2박자 (`T2`, ACCESS)** : `PSEL = 1, PENABLE = 1` — 실제 실행 시작
> 3. **끝나는 순간** : **`PSEL=1 && PENABLE=1 && PREADY=1` 인 `PCLK` 상승 엣지**! (`PREADY=0`이면 `1` 될 때까지 그대로 기다림)

---

## 1. Write (쓰기 — 기본 2클럭)

![AMBA APB3 Write Transfer (No Wait States)](./images/apb3_write_no_wait.jpg)

| 시점 | 구간 | `PSEL` | `PENABLE` | `PWRITE` | `PADDR` / `PWDATA` | `PREADY` | 무슨 일? |
|---|---|---|---|---|---|---|---|
| `T0 → T1` | IDLE | `0` | `0` | — | — | — | 대기 |
| `T1 → T2` | **SETUP** | **`1`** | `0` | **`1`** | **유효 (세팅)** | — | Master가 주소·쓸 데이터 올림 |
| `T2 → T3` | **ACCESS** | **`1`** | **`1`** | **`1`** | **그대로 유지** | **`1`** | Slave 준비 완료 |
| **`T3` 엣지** | **완료!** | `1→0` | `1→0` | `1→0` | 종료 | — | **Slave가 `PWDATA` 저장 완료!** |

---

## 2. Read (읽기 — 기본 2클럭)

> **Write랑 딱 2개만 다름!** ① `PWRITE = 0` ② 데이터(`PRDATA`)는 **Slave가 `T2`(ACCESS)부터** 올려줌.

![AMBA APB3 Read Transfer (No Wait States)](./images/apb3_read_no_wait.jpg)

| 시점 | 구간 | `PSEL` | `PENABLE` | `PWRITE` | `PADDR` | `PRDATA` (Slave→Master) | `PREADY` | 무슨 일? |
|---|---|---|---|---|---|---|---|---|
| `T0 → T1` | IDLE | `0` | `0` | — | — | — | — | 대기 |
| `T1 → T2` | **SETUP** | **`1`** | `0` | **`0`** | **유효** | 아직 없음 | — | Master가 읽을 주소 올림 |
| `T2 → T3` | **ACCESS** | **`1`** | **`1`** | **`0`** | **유효 유지** | **유효 (Slave 출력)** | **`1`** | Slave가 데이터 내보냄 |
| **`T3` 엣지** | **완료!** | `1→0` | `1→0` | — | 종료 | 종료 | — | **Master가 `PRDATA` 읽어감!** |

---

## 3. Wait State (느린 Slave — `PREADY = 0` 으로 연장)

> Slave가 아직 준비 안 됐으면 `ACCESS`에서 **`PREADY = 0`** 만 내리면 됨. Master는 **`PREADY = 1` 될 때까지 모든 신호를 얼음(고정)!**

![AMBA APB3 Write Transfer with Wait States (PREADY = 0)](./images/apb3_write_wait_states.jpg)

- `T1 → T2` (**SETUP**) : 똑같이 세팅 (`PSEL=1, PENABLE=0`)
- `T2 → T4` (**ACCESS 대기**) : `PENABLE=1`인데 `PREADY=0` → `PADDR`, `PWRITE`, `PSEL`, `PENABLE`, `PWDATA` **전부 그대로 유지**
- `T4 → T5` (**ACCESS 완료**) : Slave가 `PREADY=1` 올림 → **`T5` 상승 엣지**에서 전송 완료!

---

## 한눈에 요약 (이 조건 2개만 알면 RTL 끝)

- **Write 완료 순간** : `PCLK` 상승 엣지에서 **`PSEL && PENABLE && PWRITE && PREADY`**
- **Read 완료 순간** : `PCLK` 상승 엣지에서 **`PSEL && PENABLE && !PWRITE && PREADY`**
