`timescale 1ns / 1ps


module INSTRUCTION_MEM
	import rv32i_pkg::*;
(
	

	input  logic [31:0] instr_addr,
	output logic [31:0] instr
	

);



inst_t inst_rom [0:15];

	initial begin
		
		inst_rom[0].r = '{func7: 7'b000_0000,
					   rs2 : 5'd6,
					   rs1 : 5'd5,
					   func3 : 3'b000,
					   rd : 5'd7,
					   opcode : R_type
							};

		
		inst_rom[1].r = '{func7: 7'b010_0000,
					   rs2 : 5'd6,
					   rs1 : 5'd5,
					   func3 : 3'b000,
					   rd : 5'd8,
					   opcode : R_type
							};

		
		inst_rom[2].r = '{func7: 7'b000_0000,
					   rs2 : 5'd8,
					   rs1 : 5'd2,
					   func3 : 3'b100,
					   rd : 5'd9,
					   opcode : R_type
							};

	end
	
assign instr = inst_rom[instr_addr[31:2]];
// pc가 4씩 증가하므로 -> word align 으로 접근 가능하다 나누기 4니깐 




endmodule
