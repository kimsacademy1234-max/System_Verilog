`timescale 1ns / 1ps


// FPGA 합성용 TOP : 출력 port 가 없으면 전체 회로가 삭제되므로 PC 를 LED 로 출력
module RV32I_TOP
	import rv32i_pkg::*;
(
	input  logic        clk,
	input  logic        rst,
	output logic [15:0] led
);


logic [31:0] instr, pc;
logic [31:0] daddr;
logic [31:0] dwdata;
logic [31:0] drdata;
s_il_type_func3_t mem_control;

logic        dwe;


RV32I_CPU U_RV32I_CPU(
	.*
);

INSTRUCTION_MEM U_INSTRUCTION_MEM(
	.instr_addr(pc),
	.instr     (instr)
);

DATA_MEMORY U_DATA_MEMORY(
	.*
);


assign led = pc[15:0];       // func.c 종료 후 while(1) : 0x0074


endmodule
