// DATA_MEMORY 를 쓰기 회로 / 읽기 회로로 나눠 LUT 를 잰다 (원본 DATA_MEMORY.sv 의 식 그대로)
module DM_WRITE import rv32i_pkg::*; (input logic clk, dwe, input s_il_type_func3_t mem_control, input logic [31:0] daddr, dwdata, output logic [7:0] data_mem [0:255]);
always_ff@(posedge clk) if(dwe) if(mem_control[5:3]==3'b010) case(mem_control)
 SB: data_mem[daddr] <= dwdata[7:0];
 SH: begin data_mem[daddr] <= dwdata[7:0]; data_mem[daddr+1] <= dwdata[15:8]; end
 SW: begin data_mem[daddr] <= dwdata[7:0]; data_mem[daddr+1] <= dwdata[15:8]; data_mem[daddr+2] <= dwdata[23:16]; data_mem[daddr+3] <= dwdata[31:24]; end
endcase
endmodule
module DM_READ import rv32i_pkg::*; (input s_il_type_func3_t mem_control, input logic [31:0] daddr, input logic [7:0] data_mem [0:255], output logic [31:0] drdata);
always_comb begin drdata='0; if(mem_control[5:3]==3'b000) case(mem_control)
 LB: drdata = 32'(signed'(data_mem[daddr]));
 LH: drdata = 32'(signed'({data_mem[daddr+1],data_mem[daddr]}));
 LW: drdata = 32'(signed'({data_mem[daddr+3],data_mem[daddr+2],data_mem[daddr+1],data_mem[daddr]}));
 LBU: drdata = 32'(data_mem[daddr]);
 LHU: drdata = 32'({data_mem[daddr+1],data_mem[daddr]});
endcase end
endmodule
module DM_READ1 (input logic [7:0] daddr, input logic [7:0] data_mem [0:255], output logic [7:0] q); assign q = data_mem[daddr]; endmodule
module DM_WRITE1 (input logic clk, dwe, input logic [7:0] daddr, d, output logic [7:0] data_mem [0:255]); always_ff@(posedge clk) if(dwe) data_mem[daddr] <= d; endmodule
