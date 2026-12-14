`timescale 1ns / 1ps


// FPGA 합성용 : 시뮬레이션 전용 코드(string, $value$plusargs, 인코딩 함수) 제거
module INSTRUCTION_MEM
(
	input  logic [31:0] instr_addr,
	output logic [31:0] instr
);


// union(inst_t) 배열은 Vivado 에서 $readmemh 가 무시됨 -> logic 배열로 선언
logic [31:0] inst_rom [0:200];

initial $readmemh("rv32i_inst.mem", inst_rom);   // func.c (107 word)


assign instr = inst_rom[instr_addr[31:2]];       // PC 는 4씩 증가 -> word 단위 접근


endmodule
