// 비교용 : byte bank 4개 (조합 읽기 유지 -> single-cycle 그대로). 정렬된 주소만 지원
module DATA_MEMORY import rv32i_pkg::*; (input logic clk, dwe, input s_il_type_func3_t mem_control, input logic [31:0] daddr, dwdata, output logic [31:0] drdata);
logic [5:0] wa; logic [1:0] o; logic [3:0] be, we; logic [31:0] wd, q, s; logic st, ld;
assign wa = daddr[7:2]; assign o = daddr[1:0];
assign st = mem_control[5:3] == 3'b010; assign ld = mem_control[5:3] == 3'b000;
always_comb begin
  case (mem_control[1:0]) 2'b00: begin be = 4'b0001 << o; wd = {4{dwdata[7:0]}}; end
                          2'b01: begin be = 4'b0011 << {o[1],1'b0}; wd = {2{dwdata[15:0]}}; end
                          default: begin be = 4'b1111; wd = dwdata; end endcase
end
assign we = be & {4{dwe & st}};
for (genvar g=0; g<4; g++) begin : B
  logic [7:0] m [0:63];
  always_ff @(posedge clk) if (we[g]) m[wa] <= wd[8*g+:8];
  assign q[8*g+:8] = m[wa];
end
assign s = q >> {o,3'b000};
always_comb begin drdata = '0;
  if (ld) case (mem_control[2:0]) 3'b000: drdata = {{24{s[7]}},s[7:0]}; 3'b001: drdata = {{16{s[15]}},s[15:0]}; 3'b010: drdata = s;
                          3'b100: drdata = {24'd0,s[7:0]}; 3'b101: drdata = {16'd0,s[15:0]}; default: drdata = '0; endcase end
endmodule
