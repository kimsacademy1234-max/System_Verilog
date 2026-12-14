module tb_mem; import rv32i_pkg::*;
logic clk=0; always #5 clk=~clk; logic dwe; s_il_type_func3_t mc; logic [31:0] a,d,r0,r1; int err=0,n=0;
DATA_MEMORY A(.clk,.dwe,.mem_control(mc),.daddr(a),.dwdata(d),.drdata(r0));
DMEM_B B(.clk,.dwe,.mem_control(mc),.daddr(a),.dwdata(d),.drdata(r1));
s_il_type_func3_t S[3]='{SB,SH,SW}; s_il_type_func3_t LL[5]='{LB,LH,LW,LBU,LHU};
initial begin
 for(int i=0;i<64;i++) begin @(negedge clk); dwe=1; mc=SW; a=i*4; d=$urandom; end
 repeat(20000) begin @(negedge clk); d=$urandom; a=$urandom_range(255); dwe=$urandom_range(1); mc = dwe? S[$urandom_range(2)] : LL[$urandom_range(4)];
  if (mc[1:0]==1) a[0]=0; if (mc[1:0]==2) a[1:0]=0; #2; n++; if (r0!==r1) err++; end
 $display("MEMCMP n=%0d err=%0d",n,err); $finish; end
endmodule
