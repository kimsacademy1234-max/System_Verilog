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
go ram_bank {mem_alt.sv}
create_project -in_memory -part $P
read_verilog -sv {rv32i_pkg.sv RV32I_CPU.sv INSTRUCTION_MEM.sv DATA_MEMORY.sv soc_async.sv}
synth_design -top soc_async -part $P -mode out_of_context -flatten_hierarchy none
report_utilization -hierarchical -file rpt_soc_h.txt
report_utilization -file rpt_soc.txt
create_clock -period 10 [get_ports clk]
report_timing -max_paths 1 -file rpt_soc_t.txt
report_ram_utilization -file rpt_soc_ram.txt
