`timescale 1ns / 1ps


module tb_RV32I_TOP();
	import rv32i_pkg::*;

logic clk = 0;
logic rst = 1;


RV32I_TOP DUT(
	.*
);


always #5 clk = ~clk;


initial begin
	$fsdbDumpfile("novas.fsdb");
	$fsdbDumpvars(0,tb_RV32I_TOP,"+all");
end


//==========================================================================
// 레지스터 초기값 (경계값) : 여기만 고치면 됨
//   - 지정 안 한 레지스터는 x[i] = i 로 채움 (X 전파 방지)
//==========================================================================
logic [31:0] init_reg [0:31];

initial begin
	for (int i = 0; i < 32; i++) init_reg[i] = i;

	init_reg[0]  = 32'h0000_0000;   // x0 (hardwired 0)
	init_reg[1]  = 32'h0000_0001;   // +1
	init_reg[2]  = 32'h0000_0002;   // shift amount 2
	init_reg[4]  = 32'h8000_0000;   // SRL 대상 (MSB=1 -> 0 채움 확인)
	init_reg[5]  = 32'h0000_0020;   // 32 -> shamt[4:0]=0 경계
	init_reg[8]  = 32'h8000_0000;   // SRA 대상 (MSB=1 -> 부호 확장 확인)
	init_reg[10] = 32'hAAAA_AAAA;   // 비트 패턴
	init_reg[11] = 32'h8000_0001;   // SLL by 32(=0) -> 변화 없어야 함
	init_reg[14] = 32'h0000_0001;   // SLT/SLTU rs2 = 1
	init_reg[15] = 32'hFFFF_FFFF;   // SLT: -1 < 1 = 1 / SLTU: max < 1 = 0
	init_reg[29] = 32'h8000_0000;   // INT_MIN
	init_reg[30] = 32'h7FFF_FFFF;   // INT_MAX
	init_reg[31] = 32'hFFFF_FFFF;   // -1 / UINT_MAX
end


//==========================================================================
// Reference model
//==========================================================================
logic [31:0] ref_reg [0:31];
logic [7:0]  ref_mem [0:255];   // DUT data_mem 과 같은 크기, 초기값 X (DUT 와 동일)

// load 기대값 : DUT 와 일부러 다르게 (캐스팅 대신 직접 비트 복사) 작성
function automatic logic [31:0] ref_load(input logic [2:0] f3, input logic [31:0] addr);
	logic [7:0] b0, b1, b2, b3;
	b0 = ref_mem[addr];
	b1 = ref_mem[addr+1];
	b2 = ref_mem[addr+2];
	b3 = ref_mem[addr+3];
	case (f3)
		3'b000  : return {{24{b0[7]}}, b0};           // LB
		3'b001  : return {{16{b1[7]}}, b1, b0};       // LH
		3'b010  : return {b3, b2, b1, b0};            // LW
		3'b100  : return {24'b0, b0};                 // LBU
		3'b101  : return {16'b0, b1, b0};             // LHU
		default : return 'x;
	endcase
endfunction

function automatic logic [31:0] ref_alu(
	input logic [2:0]  f3,
	input logic [6:0]  f7,
	input logic [31:0] a,
	input logic [31:0] b
);
	case (f3)
		3'b000 : return f7[5] ? (a - b) : (a + b);                 // ADD / SUB
		3'b001 : return a << b[4:0];                               // SLL
		3'b010 : return ($signed(a) < $signed(b)) ? 32'd1 : 32'd0; // SLT
		3'b011 : return (a < b) ? 32'd1 : 32'd0;                   // SLTU
		3'b100 : return a ^ b;                                     // XOR
		3'b101 : return f7[5] ? 32'($signed(a) >>> b[4:0])         // SRA
		                      : (a >> b[4:0]);                      // SRL
		3'b110 : return a | b;                                     // OR
		3'b111 : return a & b;                                     // AND
	endcase
endfunction


// 패키지 enum 과 무관하게 opcode 별로 직접 해석 (라벨 출력 전용)
function automatic string disasm(inst_t ir);
	logic        [31:0] raw;
	logic        [2:0]  f3;
	logic               b30;
	logic        [4:0]  rd, rs1, rs2;
	logic signed [11:0] imm_i, imm_s;
	string              n;

	raw   = ir;
	f3    = raw[14:12];
	b30   = raw[30];
	rd    = raw[11:7];
	rs1   = raw[19:15];
	rs2   = raw[24:20];
	imm_i = raw[31:20];
	imm_s = {raw[31:25], raw[11:7]};

	case (raw[6:0])
		R_type : begin
			case (f3)
				3'd0 : n = b30 ? "SUB" : "ADD";
				3'd1 : n = "SLL";
				3'd2 : n = "SLT";
				3'd3 : n = "SLTU";
				3'd4 : n = "XOR";
				3'd5 : n = b30 ? "SRA" : "SRL";
				3'd6 : n = "OR";
				3'd7 : n = "AND";
			endcase
			return $sformatf("%-6s x%0d, x%0d, x%0d", n, rd, rs1, rs2);
		end
		I_type : begin
			case (f3)
				3'd0 : n = "ADDI";
				3'd1 : n = "SLLI";
				3'd2 : n = "SLTI";
				3'd3 : n = "SLTIU";
				3'd4 : n = "XORI";
				3'd5 : n = b30 ? "SRAI" : "SRLI";
				3'd6 : n = "ORI";
				3'd7 : n = "ANDI";
			endcase
			if (f3 == 3'd1 || f3 == 3'd5)
				return $sformatf("%-6s x%0d, x%0d, %0d", n, rd, rs1, raw[24:20]);
			return $sformatf("%-6s x%0d, x%0d, %0d", n, rd, rs1, imm_i);
		end
		S_type : begin
			case (f3)
				3'd0    : n = "SB";
				3'd1    : n = "SH";
				3'd2    : n = "SW";
				default : n = "S??";
			endcase
			return $sformatf("%-6s x%0d, %0d(x%0d)", n, rs2, imm_s, rs1);
		end
		IL_type : begin
			case (f3)
				3'd0    : n = "LB";
				3'd1    : n = "LH";
				3'd2    : n = "LW";
				3'd4    : n = "LBU";
				3'd5    : n = "LHU";
				default : n = "L??";
			endcase
			return $sformatf("%-6s x%0d, %0d(x%0d)", n, rd, imm_i, rs1);
		end
		B_type  : return $sformatf("B(f3=%0d) x%0d, x%0d", f3, rs1, rs2);
		default : return $sformatf("??? opcode=%b", raw[6:0]);
	endcase
endfunction


task automatic dump_regs();
	$display("---------------------------- REGISTER FILE ----------------------------");
	for (int i = 0; i < 32; i += 4) begin
		$display("x%-2d: %h   x%-2d: %h   x%-2d: %h   x%-2d: %h",
			i  , DUT.RV32I_CPU.U_DATA_PATH.REGISTER_FILE.register[i],
			i+1, DUT.RV32I_CPU.U_DATA_PATH.REGISTER_FILE.register[i+1],
			i+2, DUT.RV32I_CPU.U_DATA_PATH.REGISTER_FILE.register[i+2],
			i+3, DUT.RV32I_CPU.U_DATA_PATH.REGISTER_FILE.register[i+3]);
	end
	$display("------------------------------------------------------------------------");
endtask


//==========================================================================
// Main
//==========================================================================
int pass_cnt = 0;
int fail_cnt = 0;
int skip_cnt = 0;

// 한 줄 출력 + 판정
task automatic report(
	input logic [31:0] pc_now, input inst_t ir, input string asm_str,
	input logic [31:0] a, input logic [31:0] b, input string where,
	input logic [31:0] exp_val, input logic [31:0] got_val
);
	string head;
	head = $sformatf(" %h  %h  %-22s  %h  %h  %-7s %h  %h", pc_now, ir, asm_str, a, b, where, exp_val, got_val);
	if ($isunknown(exp_val)) begin
		$display("%s  WARN (기대값 X : 초기화 안 된 메모리 읽음)", head);
		skip_cnt++;
	end
	else if (got_val === exp_val) begin
		$display("%s  PASS", head);
		pass_cnt++;
	end
	else begin
		$display("%s  <<< FAIL", head);
		fail_cnt++;
	end
endtask


initial begin
	inst_t       ir;
	logic [31:0] raw, pc_now, a, b, exp_val, got_val;
	logic [31:0] imm_i, imm_s, addr;
	logic [2:0]  f3;
	logic [4:0]  rd, rs1, rs2;
	logic        is_store;
	int          st_size;
	string       asm_str;

	// reset 유지한 채로 레지스터 초기화 -> 같은 negedge 에서 reset 해제
	// (다음 posedge 에서 inst_rom[0] 이 정확히 한 번 실행됨)
	// data_mem 은 DUT 에서 always_ff 로 쓰므로 TB 에서 건드리지 않음 (초기값 X)
	repeat (2) @(negedge clk);
	for (int i = 0; i < 32; i++) begin
		DUT.RV32I_CPU.U_DATA_PATH.REGISTER_FILE.register[i] = init_reg[i];
		ref_reg[i] = init_reg[i];
	end
	for (int i = 0; i < 256; i++) ref_mem[i] = 'x;
	rst = 0;

	$display("=====================================================================================================");
	$display(" PC        INSTR     ASM                     rs1       rs2/imm   dest    expect    got");
	$display("=====================================================================================================");

	for (int cyc = 0; cyc < 256; cyc++) begin
		// --- negedge : 이번 사이클 명령어 캡처 & 기대값 계산 ---
		pc_now = DUT.pc;
		ir     = DUT.instr;
		raw    = ir;

		if ($isunknown(raw)) begin
			$display("[%0t] PC=%h : ROM 비어있음 (X) -> 테스트 종료", $time, pc_now);
			break;
		end

		asm_str  = disasm(ir);
		f3       = raw[14:12];
		rd       = raw[11:7];
		rs1      = raw[19:15];
		rs2      = raw[24:20];
		imm_i    = {{20{raw[31]}}, raw[31:20]};
		imm_s    = {{20{raw[31]}}, raw[31:25], raw[11:7]};
		a        = ref_reg[rs1];
		b        = ref_reg[rs2];
		is_store = 1'b0;

		case (raw[6:0])
			R_type  : exp_val = ref_alu(f3, raw[31:25], a, b);
			I_type  : begin
				b       = imm_i;
				exp_val = ref_alu(f3, (f3 == 3'b101) ? raw[31:25] : 7'b0, a, b);
			end
			IL_type : begin
				b       = imm_i;
				addr    = a + imm_i;
				exp_val = ref_load(f3, addr);
			end
			S_type  : begin
				is_store = 1'b1;
				addr     = a + imm_s;
				st_size  = (f3 == 3'b000) ? 1 : (f3 == 3'b001) ? 2 : 4;
				exp_val  = (st_size == 1) ? {24'b0, b[7:0]}  :
				           (st_size == 2) ? {16'b0, b[15:0]} : b;
			end
			default : begin
				$display(" %h  %h  %-22s  (미지원 opcode, skip)", pc_now, ir, asm_str);
				skip_cnt++;
				@(negedge clk);
				continue;
			end
		endcase

		// --- posedge 지나서 다음 negedge : 결과 확인 ---
		@(negedge clk);

		if (is_store) begin
			got_val = '0;
			for (int k = 0; k < st_size; k++) begin
				ref_mem[addr+k]     = b[8*k +: 8];
				got_val[8*k +: 8]   = DUT.U_DATA_MEMORY.data_mem[addr+k];
			end
			report(pc_now, ir, asm_str, a, b, $sformatf("M[%0d]", addr), exp_val, got_val);
		end
		else if (rd == 0) begin
			$display(" %h  %h  %-22s  %h  %h  (rd=x0, write 무시)", pc_now, ir, asm_str, a, b);
			skip_cnt++;
		end
		else begin
			got_val     = DUT.RV32I_CPU.U_DATA_PATH.REGISTER_FILE.register[rd];
			ref_reg[rd] = exp_val;
			report(pc_now, ir, asm_str, a, b, $sformatf("x%0d", rd), exp_val, got_val);
		end
	end

	$display("========================================================================");
	$display(" RESULT : PASS = %0d   FAIL = %0d   SKIP = %0d", pass_cnt, fail_cnt, skip_cnt);
	if (fail_cnt == 0) $display(" ***** ALL TESTS PASSED *****");
	else               $display(" ***** SOME TESTS FAILED *****");
	$display("========================================================================");

	dump_regs();

	$finish;
end


endmodule
