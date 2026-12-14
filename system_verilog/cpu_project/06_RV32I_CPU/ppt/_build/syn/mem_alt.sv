// 비교용 : 같은 용량, 읽기를 clock 에 맞춘 ROM / RAM, 그리고 조합 읽기 + byte bank 4개 RAM
module rom_sync(input logic clk, input logic [7:0] a, output logic [31:0] q);
(* rom_style="block" *) logic [31:0] m [0:200]; initial $readmemh("func.rom", m);
always_ff @(posedge clk) q <= m[a];
endmodule
module ram_sync(input logic clk, input logic [3:0] we, input logic [5:0] a, input logic [31:0] d, output logic [31:0] q);
(* ram_style="block" *) logic [31:0] m [0:63];
always_ff @(posedge clk) begin for (int i=0;i<4;i++) if (we[i]) m[a][8*i+:8] <= d[8*i+:8]; q <= m[a]; end
endmodule
module ram_bank(input logic clk, input logic [3:0] we, input logic [5:0] a, input logic [31:0] d, output logic [31:0] q);
for (genvar g=0; g<4; g++) begin : B
  logic [7:0] m [0:63];
  always_ff @(posedge clk) if (we[g]) m[a] <= d[8*g+:8];
  assign q[8*g+:8] = m[a];
end
endmodule
