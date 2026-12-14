set P xc7a35tcpg236-1
create_project -in_memory -part $P
read_verilog -sv {orig/rv32i_pkg.sv orig/RV32I_TOP.sv orig/RV32I_CPU.sv orig/INSTRUCTION_MEM.sv orig/DATA_MEMORY.sv}
if {[catch {synth_design -top RV32I_TOP -part $P} e]} {puts "RES orig FAIL"} else {puts "RES orig OK"}
close_project
# string 줄만 지운 원본 ($value$plusargs, union 배열 ROM 은 그대로)
create_project -in_memory -part $P
read_verilog -sv {rv32i_pkg.sv RV32I_CPU.sv orig2/INSTRUCTION_MEM.sv DATA_MEMORY.sv soc_async.sv}
if {[catch {synth_design -top soc_async -part $P -mode out_of_context} e]} {puts "RES orig2 FAIL"} else {puts "RES orig2 LUT [llength [get_cells -hier -quiet -filter {REF_NAME=~LUT*}]]"}
