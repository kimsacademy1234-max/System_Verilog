open_checkpoint ev/user/RV32I_TOP.dcp
report_utilization -hierarchical -file ev/user/h.txt
report_timing -max_paths 1 -path_type full -file ev/user/t.txt
set lut [get_cells -hier -filter {REF_NAME=~LUT*}]
set cpu [get_cells -hier -filter {REF_NAME=~LUT* && NAME=~U_RV32I_CPU/*}]
set dm  [get_cells -hier -filter {REF_NAME=~LUT* && NAME=~U_DATA_MEMORY/*}]
puts "RES all [llength $lut] cpu [llength $cpu] dmem [llength $dm]"
# data_mem FF 의 D / CE 를 만드는 LUT 가 어느 모듈에 들어 있는지
foreach pin {D CE} {
  set p [get_pins -of [get_cells -hier -filter {NAME=~U_DATA_MEMORY/*data_mem_reg* && REF_NAME=~FD*}] -filter "REF_PIN_NAME==$pin"]
  set src [get_cells -of [get_pins -leaf -of [get_nets -of $p] -filter {DIRECTION==OUT}]]
  set c [filter $src {NAME=~U_RV32I_CPU/*}]; set d [filter $src {NAME=~U_DATA_MEMORY/*}]
  puts "RES $pin drivers total [llength $src] in_cpu [llength $c] in_dmem [llength $d]"
}
# 경계 : CPU 안의 LUT 가 data_mem FF 에만 영향을 주는 개수 (1~3단 앞)
set cone [all_fanin -flat -only_cells -to [get_pins -of [get_cells -hier -filter {NAME=~U_DATA_MEMORY/*data_mem_reg* && REF_NAME=~FD*}] -filter {REF_PIN_NAME==D || REF_PIN_NAME==CE}]]
puts "RES write cone in cpu [llength [filter $cone {REF_NAME=~LUT* && NAME=~U_RV32I_CPU/*}]]"
set n 0
foreach m {U_DATA_PATH U_CONTROL_UNIT} { puts "RES sub $m [llength [get_cells -hier -quiet -filter "REF_NAME=~LUT* && NAME=~U_RV32I_CPU/$m/*"]]" }
