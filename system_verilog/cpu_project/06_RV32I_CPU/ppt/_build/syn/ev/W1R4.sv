`timescale 1ns / 1ps


module W1R4
	import rv32i_pkg::*;	
(
	input  logic        clk,
	input  logic        dwe,
	
	input  s_il_type_func3_t mem_control,

	input  logic [31:0] daddr,
	input  logic [31:0] dwdata,
	output logic [31:0] drdata

);



(* ram_style = "registers" *) logic [7:0] data_mem [0:255] ; //256byte;




always_ff@(posedge clk)begin

	if(dwe)begin
		if(mem_control[5:3] == 3'b010)begin
			
			case(mem_control)

			SB 	: begin
			 	data_mem[daddr]   <= dwdata[7:0];
			end

			default: ;
			endcase
		end

	end

end


always_comb begin

			drdata = '0;   // latch 방지 
		if(mem_control[5:3] == 3'b000)begin

			case(mem_control)


				LB 	: begin
					drdata = 32'(signed'(data_mem[daddr]));
				end

				LH 	: begin
					drdata = 32'(signed'({data_mem[daddr+1],data_mem[daddr]}));
				end

				LW : begin
					drdata = 32'(signed'({data_mem[daddr+3],data_mem[daddr+2],data_mem[daddr+1],data_mem[daddr]}));
				end
				
				LBU : begin
					drdata = 32'(data_mem[daddr]);
				end

				LHU  : begin
					drdata = 32'({(data_mem[daddr+1]),(data_mem[daddr])});

				end


			endcase


		end

	end





endmodule
