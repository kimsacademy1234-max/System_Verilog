// 지금 RTL 그대로 (출력만 밖으로 빼서 최적화로 사라지지 않게 함)
module soc_async import rv32i_pkg::*; (input logic clk, rst, output logic [31:0] pc, daddr, dwdata, output logic dwe);
logic [31:0] instr, drdata; s_il_type_func3_t mem_control;
RV32I_CPU U_CPU(.*);
INSTRUCTION_MEM U_IMEM(.instr_addr(pc), .*);
DATA_MEMORY U_DMEM(.*);
endmodule
