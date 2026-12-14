set P xc7a35tcpg236-1
proc go {top files args} { global P
  create_project -in_memory -part $P
  read_verilog -sv $files
  synth_design -top $top -part $P -mode out_of_context {*}$args
  report_utilization -hierarchical -file rpt_${top}_h.txt
  report_utilization -file rpt_${top}.txt
  foreach c {FDRE FDCE FDPE FDSE RAMB18E1 RAMB36E1} { puts "RES $top $c [llength [get_cells -hier -quiet -filter "REF_NAME==$c"]]" }
  puts "RES $top LUTRAM [llength [get_cells -hier -quiet -filter {REF_NAME=~RAM*[MXDS] && REF_NAME!~RAMB*}]]"
  puts "RES $top LUT [llength [get_cells -hier -quiet -filter {REF_NAME=~LUT*}]]"
  close_project }
go imm_real {rv32i_pkg.sv RV32I_CPU.sv imm.sv}
go imm_seq {rv32i_pkg.sv RV32I_CPU.sv imm.sv}
go rom_sync {mem_alt.sv}
go ram_sync {mem_alt.sv}
go ram_bank {mem_alt.sv}
go soc_async {rv32i_pkg.sv RV32I_CPU.sv INSTRUCTION_MEM.sv DATA_MEMORY.sv soc_async.sv} -flatten_hierarchy none
