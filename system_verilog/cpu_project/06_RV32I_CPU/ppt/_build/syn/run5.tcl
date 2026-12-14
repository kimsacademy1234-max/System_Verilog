set P xc7a35tcpg236-1
foreach t {DATA_MEMORY DM_WRITE DM_READ DM_READ1 DM_WRITE1} {
 create_project -in_memory -part $P
 read_verilog -sv {rv32i_pkg.sv DATA_MEMORY.sv ev/split.sv}
 synth_design -top $t -part $P -mode out_of_context
 report_utilization -file ev/rpt_$t.txt
 puts "RES $t LUT [llength [get_cells -hier -quiet -filter {REF_NAME=~LUT*}]] FF [llength [get_cells -hier -quiet -filter {REF_NAME=~FD*}]] F7 [llength [get_cells -hier -quiet -filter {REF_NAME==MUXF7}]] F8 [llength [get_cells -hier -quiet -filter {REF_NAME==MUXF8}]]"
 close_project
}
