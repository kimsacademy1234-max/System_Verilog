set P xc7a35tcpg236-1
foreach t {W4R4 W1R4 W4R1 W1R1} {
 create_project -in_memory -part $P
 read_verilog -sv [list rv32i_pkg.sv ev/$t.sv]
 synth_design -top $t -part $P -mode out_of_context
 report_utilization -file ev/rpt_$t.txt
 close_project
}
