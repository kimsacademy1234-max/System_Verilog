// imm_real : RTL 의 imm_extends 와 같음 / imm_seq : imm 을 위에서부터 순서대로 채운 가상 배치 (rs1·rs2·rd 자리는 그대로)
module imm_real import rv32i_pkg::*; (input logic [31:0] instr, output logic [31:0] imm_extend);
imm_extends U(.*);
endmodule
module imm_seq import rv32i_pkg::*; (input logic [31:0] instr, output logic [31:0] imm_extend);
opcode_type_t opcode; assign opcode = opcode_type_t'(instr[6:0]);
always_comb begin imm_extend = 32'd0;
 case(opcode)
  S_type  : imm_extend = 32'(signed'({instr[31:25],instr[11:7]}));
  IL_type,I_type,JALR_type: imm_extend = 32'(signed'(instr[31:20]));
  B_type  : imm_extend = 32'(signed'({instr[31:25],instr[11:7],1'b0}));
  UL_type,LA_type: imm_extend = {instr[31:12],12'd0};
  JAL_type: imm_extend = 32'(signed'({instr[31:12],1'b0}));
 endcase end
endmodule
