`timescale 1ns / 1ps


module tb_RV32I_TOP();


logic clk = 0;
logic rst = 1;



RV32I_TOP DUT(
	.*
);


always #5 clk	= ~clk;


initial begin

	#10;
	rst = 0;
	
	#150;
	




	$stop;


end










endmodule
