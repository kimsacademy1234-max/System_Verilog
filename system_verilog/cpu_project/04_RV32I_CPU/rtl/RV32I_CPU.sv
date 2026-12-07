`timescale 1ns / 1ps

import rv32i_pkg::*;

module RV32I_CPU(
	input logic clk,
	input logic rst,
	input [31:0] instr,
	input [31:0] drdata,

	output [31:0] pc,

	output logic [31:0] daddr,
	output logic [31:0] dwdata,
	output s_il_type_func3_t mem_control, 
	output logic        dwe
	

);


logic write_en;
logic alu_src;
logic wb_src;
logic branch;

alu_op_t alu_control;

control_unit U_CONTROL(

	.opcode(opcode_type_t'(instr[6:0])),
	.func3(instr[14:12]),
	.func7(instr[31:25]),
	.*



);

data_path U_DATA_PATH(

	.RA1 (register_type_t'(instr[19:15])),
    .RA2 (register_type_t'(instr[24:20])),
    .WA  (register_type_t'(instr[11:7])),
	.*

);



endmodule




module control_unit
	import rv32i_pkg::*;
(

	
	input opcode_type_t opcode,
	input logic [2:0] func3,
	input logic [6:0] func7,
	


	output logic write_en,
	output alu_op_t alu_control,
	output s_il_type_func3_t mem_control, 
	output logic alu_src,
	output logic wb_src,
	output logic branch,
	
	output logic dwe
	

);


assign mem_control = s_il_type_func3_t'({opcode[6:4],func3}); 




always_comb begin
	write_en    = 0;
	alu_control = IDLE;
	alu_src     = 0;
	dwe         = 0;
	wb_src		= 0;
	branch  	= 0;
	case(opcode)
		R_type: begin
			alu_control = alu_op_t'({func7[5],opcode[6:4],func3});
			write_en    = '1;
			alu_src     = '0;
			dwe         = '0;
			wb_src 		= 0;
		end
		S_type : begin
			alu_control = ADD;
			write_en    = '0;
			alu_src     = '1;
			dwe         = '1;
			wb_src 		= 0;
		end
		IL_type : begin
			alu_control = ADD;
			write_en    = '1;
			alu_src     = '1;
			dwe         = '0;
			wb_src 		= '1;
		end

		I_type : begin
			alu_control = (func3 == 3'b101)? alu_op_t'(
							{func7[5],opcode[6:4],func3}) :
							alu_op_t'({1'b0,opcode[6:4],func3});
			write_en    = '1;
			alu_src     = '1;
			dwe         = '0;
			wb_src 		= '0;
		end
	

		B_type : begin
			alu_control = alu_op_t'({1'b0,opcode[6:4],func3}); 
			write_en    = '0;
			alu_src     = '0;
			dwe         = '0;
			wb_src 		= '0;
			branch 		= '1;
		end



	endcase
	
end



endmodule




//===================================================================================
module data_path#(
	parameter MEM_WIDTH = 32 
)(

	input logic [31:0] instr,
	input logic alu_src,
	input logic wb_src, // 1 이면 IL-type
	input logic write_en,
	input logic clk,rst,
	input logic [31:0] drdata,
	
	input logic branch,

	input alu_op_t  alu_control,
	input register_type_t RA1,
	input register_type_t RA2,
	input register_type_t WA,

	output logic [MEM_WIDTH-1 : 0] pc,
	
	output logic [31:0] daddr,
	output logic [31:0] dwdata
);




logic [31:0] RD1, RD2;
logic [31:0] WD;
logic [31:0] imm_extend;
logic [31:0] alusrc_mux;
logic [31:0] alu_result;
logic b_taken;

logic pc_src;
logic [31:0]  pc_branch;




assign daddr = alu_result;
assign dwdata = RD2;
assign pc_src = b_taken & branch; 


program_counter U_PC_COUNT(
	.*
);

imm_extends U_IMM_EXTEND(
	.*	

);

register_file#(
	.MEM_WIDTH(MEM_WIDTH)
) REGISTER_FILE (
	.*
);


alu ALU(
	
	.alu_control(alu_control),
	.alu_0      (RD1),
	.alu_1      (alusrc_mux),
	.alu_result (alu_result),
	.b_taken(b_taken)
);

mux2x1 EXTEND_MUX(
	
	.sel     (alu_src),
	.mux_0   (RD2),
	.mux_1   (imm_extend),
	.mux_out (alusrc_mux)

);


mux2x1 DATA_MEM_MUX(


	.sel     (wb_src),
	.mux_0   (alu_result),
	.mux_1   (drdata),
	.mux_out (WD)
);


mux2x1 PC_MUX(

	.sel     (pc_src),
	.mux_0   (32'd4),
	.mux_1   (imm_extend),
	.mux_out (pc_branch)

);






endmodule





module imm_extends (

	input  logic [31:0] instr,
	output logic [31:0] imm_extend
	
);

opcode_type_t opcode;
assign opcode = opcode_type_t'(instr[6:0]);


always_comb begin
	
	imm_extend = 32'd0;
		case(opcode)

		S_type  : begin
			imm_extend = 32'(signed'({instr[31:25],instr[11:7]}));
		end

		IL_type,I_type : begin
			imm_extend = 32'(signed'(instr[31:20]));

		end

		B_type : begin
	
			imm_extend = 32'(signed'({instr[31],instr[7],instr[30:25],instr[11:8],
			1'b0}));

		end



		endcase 



end


endmodule





module program_counter#(
	parameter MEM_WIDTH = 32
)(

	input logic [31:0] pc_branch, 
	input logic clk,rst,
	output logic [MEM_WIDTH-1 : 0] pc


);


logic [31:0] pc_d;


pc_alu U_ALU_PC(

	.alu_0(pc_branch),
	.alu_1(pc),
	.alu_result(pc_d)

);


pc_register U_PC_REG(
.pc_q(pc),
.*
);



endmodule


//==========================================================================
module pc_register(
	input logic clk,rst,
	input logic [31:0] pc_d,
	output logic [31:0] pc_q

);

always_ff@(posedge clk ,posedge rst)begin
	if(rst) pc_q <= '0;
	else	pc_q <= pc_d;
end

endmodule


module pc_alu(

	input logic [31:0] alu_0,
	input logic [31:0] alu_1,
	output logic [31:0] alu_result


);

assign alu_result = alu_0 + alu_1;


endmodule


//===================================================================================

module register_file#(
	parameter MEM_WIDTH = 4
)(

	input logic clk, 
	input logic write_en,
	input register_type_t RA1,
	input register_type_t RA2,
	input register_type_t WA,
	input logic [31:0] WD, 
	output logic [31:0] RD1,
	output logic [31:0] RD2

);

logic [31:0] register [0:MEM_WIDTH-1];




always@(posedge clk)begin

	if(write_en)begin
		register[WA] <= WD;
		end


end


assign RD1 = (RA1=='0) ? '0 : register[RA1];
assign RD2 = (RA2=='0) ? '0 : register[RA2];





endmodule




module alu
	import rv32i_pkg::*;
(

	input alu_op_t alu_control,
	input logic [31:0] alu_0,
	input logic [31:0] alu_1,
	output logic [31:0] alu_result,
	output logic b_taken


);



logic [4:0] shamt;
assign shamt = alu_1[4:0];



always_comb begin

	alu_result = '0;
	b_taken    = '0;
	case(alu_control)
		ADD,ADDI     : alu_result = alu_0 + alu_1;
		SUB          : alu_result = alu_0 - alu_1;
		XOR,XORI     : alu_result = alu_0 ^ alu_1;
		OR,ORI       : alu_result = alu_0 | alu_1;
		AND,ANDI     : alu_result = alu_0 & alu_1;
		SLL,SLLI     : alu_result = alu_0 << shamt;
		SRL,SRLI     : alu_result = alu_0 >> shamt;
		SRA,SRAI     : alu_result = $signed(alu_0) >>> shamt;
		SLT,SLTI     : alu_result = ($signed(alu_0) < $signed(alu_1))? 32'd1 : 32'd0;
        SLT_U,SLTI_U : alu_result = (alu_0 < alu_1)? 32'd1 : 32'd0;
		BEQ          : b_taken    = (alu_0 == alu_1)? 1:0;
		BNE          : b_taken    = (alu_0 != alu_1)? 1:0;
		BLT          : b_taken    = ($signed(alu_0) < $signed(alu_1))? 1:0;
		BGE          : b_taken    = ($signed(alu_0) >= $signed(alu_1))? 1:0;
		BLT_U        : b_taken    = (alu_0 < alu_1)? 1:0;
		BGE_U        : b_taken    = (alu_0 >=  alu_1)? 1:0;


		default : alu_result = 'x;

	endcase	

end


endmodule




module mux2x1(

	input logic sel,
	input logic [31:0] mux_0,
	input logic [31:0] mux_1,
	
	output logic [31:0] mux_out


);



assign mux_out =  sel ? mux_1 : mux_0; 



endmodule



