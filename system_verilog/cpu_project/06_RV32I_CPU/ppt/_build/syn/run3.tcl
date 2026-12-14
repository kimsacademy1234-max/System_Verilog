set P xc7a35tcpg236-1
proc rep {t} { puts "RES $t LUT [llength [get_cells -hier -quiet -filter {REF_NAME=~LUT*}]] FF [llength [get_cells -hier -quiet -filter {REF_NAME=~FD*}]]" }
# 1) 원본 그대로
create_project -in_memory -part $P
read_verilog -sv [glob orig/*.sv]
if {[catch {synth_design -top RV32I_TOP -part $P} e]} {puts "RES orig FAIL $e"} else {rep orig}
close_project
# 2) 시뮬레이션 코드와 ROM 선언만 고침, TOP 은 출력 port 없음
create_project -in_memory -part $P
read_verilog -sv {rv32i_pkg.sv RV32I_CPU.sv INSTRUCTION_MEM.sv DATA_MEMORY.sv orig/RV32I_TOP.sv}
synth_design -top RV32I_TOP -part $P
rep top_no_output
close_project
# 3) Data memory 를 byte bank 4개로
create_project -in_memory -part $P
read_verilog -sv {rv32i_pkg.sv RV32I_CPU.sv INSTRUCTION_MEM.sv DATA_MEMORY_BANK.sv soc_async.sv}
synth_design -top soc_async -part $P -mode out_of_context -flatten_hierarchy none
report_utilization -hierarchical -file rpt_bank_h.txt
create_clock -period 10 [get_ports clk]
report_timing -max_paths 1 -file rpt_bank_t.txt
rep bank
