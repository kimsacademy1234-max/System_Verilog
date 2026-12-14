`timescale 1ns / 1ps


module INSTRUCTION_MEM
	import rv32i_pkg::*;
(
	

	input  logic [31:0] instr_addr,
	output logic [31:0] instr
	

);



logic [31:0] inst_rom [0:200];


//==========================================================================
// 인코딩 헬퍼 : imm 은 그냥 정수로 넣으면 됨 (음수 OK, 12bit 로 잘림)
//==========================================================================
// I-type ALU : enc_i(ADDI, x16, x0, -1)   / shift 는 imm = shamt
// op 는 7bit alu_config_t (ADDI, SLLI ...) : func3 = op[2:0] 만 사용
function automatic inst_t enc_i(alu_config_t op, logic [4:0] r_d, logic [4:0] r_s1, int imm);
	inst_t       t;
	logic [11:0] imm12;
	imm12 = imm[11:0];
	if (op == SLLI || op == SRLI || op == SRAI)
		imm12[11:5] = (op == SRAI) ? 7'b010_0000 : 7'b000_0000;
	t.i = '{imm: imm12, rs1: r_s1, func3: op[2:0], rd: r_d, opcode: I_type};
	return t;
endfunction

// Store : enc_s(SW, x29, x26, 0)  ->  SW x29, 0(x26)
function automatic inst_t enc_s(s_il_type_func3_t op, logic [4:0] r_s2, logic [4:0] r_s1, int imm);
	inst_t       t;
	logic [11:0] imm12;
	imm12 = imm[11:0];
	t.s = '{imm_11_5: imm12[11:5], rs2: r_s2, rs1: r_s1, func3: op[2:0],
	        imm_4_0: imm12[4:0], opcode: S_type};
	return t;
endfunction

// Load : enc_l(LW, x16, x26, 0)  ->  LW x16, 0(x26)
function automatic inst_t enc_l(s_il_type_func3_t op, logic [4:0] r_d, logic [4:0] r_s1, int imm);
	inst_t       t;
	logic [11:0] imm12;
	imm12 = imm[11:0];
	t.i = '{imm: imm12, rs1: r_s1, func3: op[2:0], rd: r_d, opcode: IL_type};
	return t;
endfunction

// Branch : enc_b(BEQ, x6, x7, 8)  ->  BEQ x6, x7, +8   (offset = byte 단위, 짝수, 현재 PC 기준)
// op 는 7bit alu_config_t (BEQ, BNE ...) : func3 = op[2:0] 만 사용
function automatic inst_t enc_b(alu_config_t op, logic [4:0] r_s1, logic [4:0] r_s2, int off);
	inst_t       t;
	logic [12:0] imm13;
	imm13 = off[12:0];
	t.b = '{imm_12: imm13[12], imm_10_5: imm13[10:5], rs2: r_s2, rs1: r_s1, func3: op[2:0],
	        imm_4_1: imm13[4:1], imm_11: imm13[11], opcode: B_type};
	return t;
endfunction

// U-type : enc_u(UL_type, x10, 20'h80000) -> LUI   x10, 0x80000  (rd = imm20 << 12)
//          enc_u(LA_type, x14, 20'h00001) -> AUIPC x14, 0x00001  (rd = PC + (imm20 << 12))
function automatic inst_t enc_u(opcode_type_t op, logic [4:0] r_d, logic [19:0] imm20);
	inst_t t;
	t = {imm20, r_d, op};
	return t;
endfunction

// JAL  : enc_jal(x1, 8)        -> JAL  x1, +8      (rd = PC+4, PC = PC + off / off = byte 단위, 짝수)
function automatic inst_t enc_jal(logic [4:0] r_d, int off);
	inst_t       t;
	logic [20:0] imm21;
	imm21 = off[20:0];
	t = {imm21[20], imm21[10:1], imm21[11], imm21[19:12], r_d, JAL_type};
	return t;
endfunction

// JALR : enc_jalr(x6, x5, 12)  -> JALR x6, 12(x5)  (rd = PC+4, PC = (rs1 + imm) & ~1)
function automatic inst_t enc_jalr(logic [4:0] r_d, logic [4:0] r_s1, int imm);
	inst_t       t;
	logic [11:0] imm12;
	imm12 = imm[11:0];
	t = {imm12, r_s1, 3'b000, r_d, JALR_type};
	return t;
endfunction


`ifdef SIM_ROM
// 실행 옵션 +ROM=<경로> 로 읽을 파일 지정 (없으면 기본값)

`endif

		// add rd rs1 rs2
	initial $readmemh("func.rom", inst_rom);
assign instr = inst_rom[instr_addr[31:2]];
// pc가 4씩 증가하므로 -> word align 으로 접근 가능하다 나누기 4니깐 




endmodule
