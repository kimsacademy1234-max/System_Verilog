#!/usr/bin/env python3
"""
Generate UVM-based RV32I CPU Verification Specification Excel Workbook.
Output: verification/RV32I_CPU_Verification_Spec.xlsx
"""

import math
import os
import unicodedata
from datetime import date

import openpyxl
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

# =============================================================================
# Styling Constants (Clean Navy / Slate Engineering Theme)
# =============================================================================
FONT_FAMILY = "Malgun Gothic"

COLOR_NAVY_DARK = "1B365D"
COLOR_NAVY_MED = "2C5282"
COLOR_HEADER_BG = "D9E2EC"
COLOR_HEADER_FG = "102A43"
COLOR_ZEBRA = "F8FAFC"
COLOR_WHITE = "FFFFFF"
COLOR_BORDER = "CBD5E1"
COLOR_SUBTOTAL_BG = "E2E8F0"

BADGE_COLORS = {
    "P0": ("FEE2E2", "991B1B", True),
    "P1": ("FEF3C7", "92400E", True),
    "P2": ("DBEAFE", "1E40AF", False),
    "High": ("FEE2E2", "991B1B", True),
    "Medium": ("FEF3C7", "92400E", True),
    "Low": ("DBEAFE", "1E40AF", False),
    "Info": ("F1F5F9", "475569", False),
    "Pass": ("DCFCE7", "166534", True),
    "Fail": ("FEE2E2", "991B1B", True),
    "Blocked": ("FEF3C7", "92400E", True),
    "Not Run": ("F1F5F9", "475569", False),
    "In-Scope": ("DCFCE7", "166534", True),
    "Out-of-Scope": ("F1F5F9", "64748B", False),
    "Covered": ("DCFCE7", "166534", False),
    "Partial": ("FEF3C7", "92400E", True),
    "Gap (Overwritten)": ("FEE2E2", "991B1B", True),
    "N/A": ("F1F5F9", "64748B", False),
    "Active": ("DBEAFE", "1E40AF", True),
    "Passive": ("F1F5F9", "334155", False),
    "Reactive": ("EDE9FE", "5B21B6", True),
}

THIN_SIDE = Side(style="thin", color=COLOR_BORDER)
MED_NAVY_SIDE = Side(style="medium", color=COLOR_NAVY_DARK)
DOUBLE_BOTTOM_SIDE = Side(style="double", color=COLOR_NAVY_DARK)

BORDER_CELL = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)
BORDER_HEADER = Border(left=THIN_SIDE, right=THIN_SIDE, top=MED_NAVY_SIDE, bottom=MED_NAVY_SIDE)
BORDER_TOTAL = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=DOUBLE_BOTTOM_SIDE)

FONT_TITLE = Font(name=FONT_FAMILY, size=14, bold=True, color=COLOR_WHITE)
FONT_SUBTITLE = Font(name=FONT_FAMILY, size=9.5, italic=True, color="E2E8F0")
FONT_SECTION = Font(name=FONT_FAMILY, size=10.5, bold=True, color=COLOR_WHITE)
FONT_HEADER = Font(name=FONT_FAMILY, size=9.5, bold=True, color=COLOR_HEADER_FG)
FONT_BODY = Font(name=FONT_FAMILY, size=9.2, bold=False, color="1E293B")
FONT_BODY_BOLD = Font(name=FONT_FAMILY, size=9.2, bold=True, color="0F172A")
FONT_MONO = Font(name="Consolas", size=8.8, bold=False, color="0F172A")

FILL_TITLE = PatternFill("solid", fgColor=COLOR_NAVY_DARK)
FILL_SECTION = PatternFill("solid", fgColor=COLOR_NAVY_MED)
FILL_HEADER = PatternFill("solid", fgColor=COLOR_HEADER_BG)
FILL_ZEBRA = PatternFill("solid", fgColor=COLOR_ZEBRA)
FILL_WHITE = PatternFill("solid", fgColor=COLOR_WHITE)
FILL_SUBTOTAL = PatternFill("solid", fgColor=COLOR_SUBTOTAL_BG)

ALIGN_LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
ALIGN_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
ALIGN_RIGHT = Alignment(horizontal="right", vertical="center", wrap_text=True)


# =============================================================================
# Helper Functions
# =============================================================================
def display_width(text: str) -> float:
    if text is None:
        return 0.0
    s = str(text)
    w = 0.0
    for ch in s:
        eaw = unicodedata.east_asian_width(ch)
        w += 1.85 if eaw in ("W", "F") else 1.0
    return w


def estimate_row_height(values, col_widths, min_height=22, line_height=14.5):
    max_lines = 1
    for val, col_w in zip(values, col_widths):
        if val is None:
            continue
        s = str(val)
        if s.startswith("="):
            continue
        usable = max(col_w - 3.0, 6.0)
        lines = 0
        for part in s.split("\n"):
            w = display_width(part)
            lines += max(1, math.ceil(w / usable))
        if lines > max_lines:
            max_lines = lines
    return max(min_height, max_lines * line_height + 8)


def style_title_banner(ws, max_col, title, subtitle):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    c1 = ws.cell(1, 1, title)
    c1.font = FONT_TITLE
    c1.fill = FILL_TITLE
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 30

    c2 = ws.cell(2, 1, subtitle)
    c2.font = FONT_SUBTITLE
    c2.fill = FILL_TITLE
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 20

    for col in range(1, max_col + 1):
        ws.cell(1, col).fill = FILL_TITLE
        ws.cell(2, col).fill = FILL_TITLE


def add_section_header(ws, row, max_col, text):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=max_col)
    c = ws.cell(row, 1, text)
    c.font = FONT_SECTION
    c.fill = FILL_SECTION
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for col in range(1, max_col + 1):
        ws.cell(row, col).fill = FILL_SECTION
    ws.row_dimensions[row].height = 24


def style_table_header(ws, row, headers):
    for col_idx, h in enumerate(headers, start=1):
        cell = ws.cell(row, col_idx, h)
        cell.font = FONT_HEADER
        cell.fill = FILL_HEADER
        cell.alignment = ALIGN_CENTER
        cell.border = BORDER_HEADER
    ws.row_dimensions[row].height = 26


def apply_badge(cell, val):
    key = str(val) if val is not None else ""
    if key in BADGE_COLORS:
        bg, fg, bold = BADGE_COLORS[key]
        cell.fill = PatternFill("solid", fgColor=bg)
        cell.font = Font(name=FONT_FAMILY, size=8.8, bold=bold, color=fg)
        cell.alignment = ALIGN_CENTER


def add_status_validation_and_cf(ws, col_letter, start_row, end_row):
    dv = DataValidation(
        type="list",
        formula1='"Not Run,Pass,Fail,Blocked"',
        allow_blank=False,
    )
    ws.add_data_validation(dv)
    rng = f"{col_letter}{start_row}:{col_letter}{end_row}"
    dv.add(rng)

    rules = [
        ("Pass", "DCFCE7", "166534", True),
        ("Fail", "FEE2E2", "991B1B", True),
        ("Blocked", "FEF3C7", "92400E", True),
        ("Not Run", "F1F5F9", "475569", False),
    ]
    for label, bg, fg, bold in rules:
        ws.conditional_formatting.add(
            rng,
            CellIsRule(
                operator="equal",
                formula=[f'"{label}"'],
                fill=PatternFill("solid", fgColor=bg),
                font=Font(name=FONT_FAMILY, size=8.8, bold=bold, color=fg),
            ),
        )


def configure_sheet_views(ws, col_widths, freeze_cell=None, landscape=True):
    ws.views.sheetView[0].showGridLines = True
    if freeze_cell:
        ws.freeze_panes = freeze_cell
    for idx, w in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE if landscape else ws.ORIENTATION_PORTRAIT
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0


# =============================================================================
# Test Plan Data (Sheet 5: 05_Test_Plan)
# Columns:
#  1: TC_ID
#  2: Category
#  3: Sub-Feature
#  4: Priority
#  5: Test Objective (검증 목적)
#  6: Verification Rationale (기준 근거 — 왜 이 시나리오를 검증해야 하는가)
#  7: Pre-Condition / UVM Stimulus (입력 시나리오)
#  8: Expected Result (기대 결과)
#  9: UVM Test / Sequence
# 10: Check Method
# 11: Coverage ID
# 12: Status
# =============================================================================
TEST_CASES = [
    # 1. Reset & PC Control
    (
        "TC_RST_001", "Reset/PC", "Async Reset 초기화", "P0",
        "rst=1 인가 시 PC가 비동기적으로 0x0000_0000으로 초기화되고 해제 후 정상 실행되는지 검증",
        "[RTL/Spec 근거] pc_register(RV32I_CPU.sv:455)는 always_ff @(posedge clk, posedge rst)의 비동기 Active-High 리셋으로 구현됨. 전원 인가 및 초기 부트 시 결정론적 시작 주소(0x0) 보장이 CPU 실행의 최우선 전제 조건임.",
        "rv32i_rst_seq로 rst=1 인가(클럭 엣지와 무관한 비동기 시점 포함) -> 2클럭 유지 -> negedge clk에서 rst=0 해제 후 NOP/ADDI 시퀀스 인가",
        "rst=1 상승 즉시 pc == 32'h0000_0000; rst 해제 후 첫 posedge clk에서 PC=0x0 명령어 실행 및 PC=0x4 갱신",
        "rv32i_reset_test / rv32i_rst_init_seq", "UVM Scb + SVA_001", "COV_RST_01", "Not Run"
    ),
    (
        "TC_RST_002", "Reset/PC", "Reset 중 Write 보호 확인", "P0",
        "rst=1 유지 중 posedge clk에서 PC=0 명령어에 의한 의도치 않은 RegFile/DMEM 쓰기 발생 여부 검증",
        "[RTL 결함 리스크 근거] 현 RTL은 rst가 pc_register에만 연결되어 있고 control_unit(write_en, dwe), register_file, DATA_MEMORY에는 리셋 게이팅이 없음. rst=1 동안 PC=0의 명령어가 조합 논리로 디코딩되어 posedge clk마다 RegFile/DMEM이 오염될 위험이 존재하므로 반드시 검증해야 함.",
        "PC=0 위치에 SW x1, 0(x0) 또는 ADDI x1, x0, 99 배치 후 rst=1 상태를 3클럭 유지하며 RegFile/DMEM 상태 감시",
        "리셋 기간 중 RegFile/DMEM 상태 변화 없어야 정상 (현 RTL 미게이팅 시 쓰기 발생 감지 -> SVA_009 Warning 및 설계 피드백)",
        "rv32i_reset_test / rv32i_rst_write_prot_seq", "UVM Scb + SVA_009", "COV_RST_02", "Not Run"
    ),
    (
        "TC_RST_003", "Reset/PC", "순차 PC +4 증가", "P0",
        "비분기/비점프 명령어 실행 시 매 사이클 PC가 정확히 +4 증가하는지 검증",
        "[RV32I ISA Spec 근거] RV32I 기본 명령어 길이는 고정 32-bit(4바이트)이며, 제어 흐름 변경(Branch Taken/JAL/JALR)이 없는 모든 명령어는 PC <- PC + 4를 만족해야 함. PC_ALU_0(32'd4 가산) 및 PC_MUX(sel=0) 기본 경로 정합성 확보 필수.",
        "ADDI/ADD/LUI/SW/LW 등 비분기 명령어 16개 연속 시퀀스 인가",
        "매 사이클 pc_next == pc_curr + 32'd4 (Scoreboard 및 SVA_007 0 Error)",
        "rv32i_reset_test / rv32i_pc_seq_inc_seq", "UVM Scb + SVA_007", "COV_PC_01", "Not Run"
    ),
    (
        "TC_RST_004", "Reset/PC", "동작 중 Mid-Reset 복구", "P1",
        "실행 도중(PC != 0, 분기/메모리 접근 진행 중) rst 재인가 시 PC=0 복귀 및 재실행 안정성 검증",
        "[시스템 안정성 근거] 워치독/외부 리셋 등 런타임 중 비동기 리셋이 발생했을 때 제어 경로가 X 상태나 이전 분기 타겟에 고착되지 않고 초기 주소(0x0)부터 정상 재기동할 수 있어야 함.",
        "연산 및 분기 실행으로 PC=0x40 도달 시점에 rv32i_rst_seq로 비동기 rst=1 재인가(2클럭) -> rst=0 해제 후 새 시퀀스 실행",
        "rst 인가 즉시 PC=0x0000_0000 복귀, 해제 후 제어/데이터 경로 X 없이 정상 실행 재개",
        "rv32i_reset_test / rv32i_mid_reset_seq", "UVM Scb + SVA_001/008", "COV_RST_01", "Not Run"
    ),

    # 2. Register File
    (
        "TC_REG_001", "RegFile", "x0 Hardwired Zero (Read/Write)", "P0",
        "모든 쓰기 가능 명령어에서 rd=x0 지정 시 쓰기가 무시되고 x0 읽기가 항상 0을 반환하는지 검증",
        "[RV32I ISA Spec 근거] RV32I §2.1은 x0를 모든 비트가 0으로 하드와이어된 상수 레지스터로 규정하며, 컴파일러는 NOP(ADDI x0,x0,0) 및 링크 무시 점프(JAL x0, off)에 이를 필수 활용함. register_file의 WA!='0 가드 및 RA=='0 MUX 누락 시 전체 ISA 실행이 붕괴됨.",
        "ADDI x0,x0,123 / LUI x0,0xFFFFF / AUIPC x0,1 / LW x0,0(x1) / JAL x0,+8 / JALR x0,0(x1) 실행 후 x0를 rs1, rs2로 읽는 연산 수행",
        "모든 명령어 실행 후 RA1=x0, RA2=x0 읽기 결과 항상 32'h0000_0000 (SVA_002 0 Error)",
        "rv32i_regfile_test / rv32i_x0_prot_seq", "UVM Scb + SVA_002", "COV_REG_01", "Not Run"
    ),
    (
        "TC_REG_002", "RegFile", "전 레지스터(x1~x31) 개별 R/W", "P0",
        "x1~x31 31개 범용 레지스터 전체가 주소 앨리어싱 없이 독립적으로 읽기/쓰기되는지 검증",
        "[RTL 파라미터 리스크 근거] register_file(RV32I_CPU.sv:481)의 기본 파라미터가 MEM_WIDTH=4로 선언되어 있어(data_path에서 32로 오버라이드), 주소 디코딩 오류·인덱스 절삭·포트 폭 불일치로 인한 상위 레지스터(x4~x31) 앨리어싱 여부를 전수 검증해야 함.",
        "x1~x31에 서로 다른 고유 비트 패턴(0xA5A5_0001 ~ 0xA5A5_001F) 기록 후, 모든 레지스터 쌍을 RA1 및 RA2로 교차 읽기",
        "31개 레지스터 모두 기록된 고유 값과 100% 일치하며 인접 레지스터 간 간섭 없음",
        "rv32i_regfile_test / rv32i_all_reg_rw_seq", "UVM Scb", "COV_REG_02", "Not Run"
    ),
    (
        "TC_REG_003", "RegFile", "동일 레지스터 동시 Read/Write", "P0",
        "Single-cycle에서 rd == rs1, rd == rs2, rd == rs1 == rs2 연산이 조합 루프 없이 정상 갱신되는지 검증",
        "[Single-Cycle 마이크로아키텍처 근거] 단일 사이클 CPU는 조합 읽기(RA1/RA2) 결과를 ALU/DMEM을 거쳐 동일 클럭 posedge에 WA로 기록함. 읽기와 쓰기 대상이 동일 레지스터일 때 posedge 직전까지 구(Old) 값이 유지되고 엣지 직후 신(New) 값으로 정확히 1회만 갱신됨을 입증해야 함.",
        "ADD x5,x5,x5 / SUB x6,x6,x6 / ADDI x7,x7,1 / SLLI x8,x8,1 / LW x9,0(x9) 실행",
        "각 명령어가 실행 전 레지스터 값을 피연산자로 사용하여 정확히 1회 갱신된 결과 저장",
        "rv32i_regfile_test / rv32i_same_reg_rw_seq", "UVM Scb", "COV_REG_03", "Not Run"
    ),
    (
        "TC_REG_004", "RegFile", "S/B-type 실행 시 RegFile 쓰기 차단", "P1",
        "Store 및 Branch 명령어 실행 중 RegFile이 전혀 변경되지 않는지 검증",
        "[RTL 배선 근거] data_path는 opcode와 무관하게 instr[11:7]을 WA 포트에 직결함. S-type(imm_4_0)과 B-type(imm_4_1, imm_11)에서는 이 비트 필드에 0이 아닌 오프셋 값이 들어오므로 control_unit의 write_en=0 제어가 실패하면 임의의 레지스터가 즉시 손상됨.",
        "x1~x31 사전 초기화 후 instr[11:7] != 0이 되도록 오프셋을 설정한 SB/SH/SW 및 BEQ/BNE/BLT 실행",
        "S-type 및 B-type 실행 전후 x1~x31 전체 레지스터 값 100% 보존 (SVA_004 0 Error)",
        "rv32i_regfile_test / rv32i_no_regwr_seq", "UVM Scb + SVA_004", "COV_REG_04", "Not Run"
    ),

    # 3. R-type ALU (10 instructions)
    (
        "TC_ALU_R_001", "R-type", "ADD (일반 및 Overflow Wrap)", "P0",
        "ADD 연산의 양수/음수/0/오버플로우 wrap-around 정확성 검증",
        "[RV32I ISA Spec 근거] RV32I §2.4.2는 정수 산술 오버플로우 예외를 발생시키지 않고 2의 보수 하위 32비트 모듈러 결과를 반환하도록 규정함. INT_MAX+1, INT_MIN+INT_MIN, 0xFFFF_FFFF+1 등 캐리 전파 최장 경로 검증 필수.",
        "ADD: (0+0), (1+-1), (0x7FFF_FFFF+1), (0x8000_0000+0x8000_0000), (0xFFFF_FFFF+1) 시퀀스",
        "0x0, 0x0, 0x8000_0000, 0x0000_0000, 0x0000_0000 출력 및 Scoreboard 일치",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),
    (
        "TC_ALU_R_002", "R-type", "SUB (일반 및 Underflow Wrap)", "P0",
        "SUB 연산의 양수/음수/동일값/언더플로우 정확성 검증",
        "[RTL/ISA 근거] R-type에서 ADD(func7[5]=0)와 SUB(func7[5]=1)는 오직 instr[30] 1비트 차이로 구분됨. 피연산자 순서(alu_0 - alu_1) 오류 및 borrow 전파(0-1, INT_MIN-1) 버그를 조기 검출하기 위해 경계값 검증이 필수적임.",
        "SUB: (0-1), (0x8000_0000-1), (0x7FFF_FFFF-0x8000_0000), (x-x), (10-25)",
        "0xFFFF_FFFF, 0x7FFF_FFFF, 0xFFFF_FFFF, 0x0, 0xFFFF_FFF1 출력",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),
    (
        "TC_ALU_R_003", "R-type", "SLL (Shift Left Logical)", "P0",
        "SLL의 shamt 0, 1, 15, 31 경계 및 rs2 상위 27비트 무시(>=32) 검증",
        "[RV32I ISA Spec 근거] RV32I §2.4.2는 레지스터 시프트 시 rs2의 하위 5비트(rs2[4:0])만 시프트 양으로 사용하고 상위 27비트는 무시하도록 규정함. 만약 32-bit 전체로 시프트하면 rs2=32일 때 결과가 0이 되는 치명적 버그가 발생함.",
        "rs1=0x0000_0001 / 0x8000_0001에 대해 rs2=0, 1, 15, 31, 32(0x20), 33(0x21), 0xFFFF_FFFF 인가",
        "rs2=32 -> 변화 없음(shamt=0); rs2=33 -> <<1; rs2=31 -> bit0가 bit31로 이동",
        "rv32i_alu_r_test / rv32i_shift_bnd_seq", "UVM Scb", "COV_SHIFT", "Not Run"
    ),
    (
        "TC_ALU_R_004", "R-type", "SLT (Signed Less Than)", "P0",
        "SLT 부호 있는 32-bit 비교 경계값 검증",
        "[RTL/ISA 근거] SystemVerilog에서 기본 logic 벡터는 unsigned이므로 $signed 캐스팅 누락 시 음수(-1=0xFFFF_FFFF)가 양수(+1)보다 크다고 오판함. 부호가 다른 경계값(-1 vs +1, INT_MIN vs INT_MAX) 및 동일값(Strict <) 검증이 반드시 필요함.",
        "SLT: (-1 vs 1), (1 vs -1), (INT_MIN vs INT_MAX), (INT_MAX vs INT_MIN), (-1 vs -1), (0 vs 0)",
        "1, 0, 1, 0, 0, 0 (참=32'd1, 거짓=32'd0)",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),
    (
        "TC_ALU_R_005", "R-type", "SLTU (Unsigned Less Than)", "P0",
        "SLTU 부호 없는 32-bit 비교 경계값 검증",
        "[RV32I ISA Spec 근거] SLTU는 0x8000_0000~0xFFFF_FFFF를 큰 양수로 취급해야 하며, 특히 SLTU rd, x0, rs2는 컴파일러가 SNEZ(rs2 != 0) 구현에 활용함. SLT와 부호 해석이 정확히 반대되는 경계쌍으로 검증해야 함.",
        "SLTU: (0xFFFF_FFFF vs 1), (0 vs 0xFFFF_FFFF), (0x7FFF_FFFF vs 0x8000_0000), (0 vs 0), (0 vs 1)",
        "0, 1, 1, 0, 1 출력",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),
    (
        "TC_ALU_R_006", "R-type", "XOR (Bitwise XOR)", "P0",
        "XOR 비트 패턴(교차 비트, 동일값=0, All-1 반전, 0 항등) 검증",
        "[기능/토글 근거] 32비트 전 비트 레인의 독립적 XOR 연산 및 게이트 고착(Stuck-at-0/1) 결함 검출을 위해 0xAAAA_AAAA / 0x5555_5555 교차 패턴과 자기 자신/반전 패턴 검증이 필요함.",
        "XOR: (0xAAAA_AAAA ^ 0x5555_5555), (x ^ x), (x ^ 0xFFFF_FFFF), (x ^ 0)",
        "0xFFFF_FFFF, 0x0000_0000, ~x, x 출력",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),
    (
        "TC_ALU_R_007", "R-type", "SRL (Shift Right Logical)", "P0",
        "SRL의 MSB=1 입력에 대한 0-fill 및 shamt 0/1/31/32 경계 검증",
        "[RTL/ISA 근거] SRL(func7[5]=0)은 SRA(func7[5]=1)와 func3=101을 공유하므로 MSB=1(0x8000_0000) 입력 시 부호 확장이 아닌 0으로 채워짐을 반드시 확인해야 함. 또한 rs2[4:0] 마스킹 검증 필수.",
        "rs1=0x8000_0000 / 0xFFFF_FFFF에 대해 rs2=0, 1, 4, 31, 32 인가",
        "상위 비트가 항상 0으로 채워짐 (0x8000_0000 >> 31 = 0x0000_0001, >> 32 = 0x8000_0000)",
        "rv32i_alu_r_test / rv32i_shift_bnd_seq", "UVM Scb", "COV_SHIFT", "Not Run"
    ),
    (
        "TC_ALU_R_008", "R-type", "SRA (Shift Right Arithmetic)", "P0",
        "SRA의 음수(MSB=1) 부호 확장(1-fill) 및 양수(MSB=0) 0-fill 검증",
        "[RTL 함정 근거] Verilog/SV에서 >>> 연산자는 좌변이 unsigned이면 논리 시프트로 동작함(alu.sv:555의 $signed(alu_0) >>> shamt 필수 검증). 음수(MSB=1)와 양수(MSB=0) 양쪽을 모두 검증해야 부호 복제 오류를 완전히 차단할 수 있음.",
        "rs1=0x8000_0000 및 0x7FFF_FFFF에 대해 rs2=0, 1, 4, 31, 32 인가",
        "MSB=1: 0x8000_0000>>>31 = 0xFFFF_FFFF; MSB=0: 0x7FFF_FFFF>>>31 = 0x0000_0000",
        "rv32i_alu_r_test / rv32i_shift_bnd_seq", "UVM Scb", "COV_SHIFT", "Not Run"
    ),
    (
        "TC_ALU_R_009", "R-type", "OR (Bitwise OR)", "P0",
        "OR 비트 패턴(교차 비트, 0 항등, All-1 포화) 검증",
        "[기능/토글 근거] 32비트 전 비트 위치의 OR 논리 정합성 및 alu_control 디코딩(func3=110)이 XOR(100)/AND(111)와 혼선되지 않음을 검증하기 위해 상보 패턴 및 경계 패턴이 필요함.",
        "OR: (0xAAAA_AAAA | 0x5555_5555), (x | 0), (x | 0xFFFF_FFFF)",
        "0xFFFF_FFFF, x, 0xFFFF_FFFF 출력",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),
    (
        "TC_ALU_R_010", "R-type", "AND (Bitwise AND)", "P0",
        "AND 비트 마스킹 및 교차 비트 패턴 검증",
        "[기존 TB 결함 근거] 기존 INSTRUCTION_MEM.sv(L150, L161)에서 inst_rom[5]가 SLL로 중복 덮어쓰기되어 AND 명령어는 단 한 번도 실측 검증되지 않았음. ISA 100% 검증을 위해 필수 보완 항목임.",
        "AND: (0xAAAA_AAAA & 0x5555_5555), (0xFFFF_FFFF & x), (0x1234_5678 & 0x00FF_00FF), (0 & x)",
        "0x0000_0000, x, 0x0034_0078, 0x0000_0000 출력",
        "rv32i_alu_r_test / rv32i_alu_r_directed_seq", "UVM Scb", "COV_ALU_R", "Not Run"
    ),

    # 4. I-type ALU (9 instructions)
    (
        "TC_ALU_I_001", "I-type", "ADDI (Sign-Ext & bit30=1 경계)", "P0",
        "ADDI의 12-bit signed immediate 확장(-2048 ~ +2047) 및 오버플로우/언더플로우 검증",
        "[RTL 디코딩 핵심 근거] I-type에는 SUBI가 없으므로 imm의 bit[10](=instr[30]=func7[5])이 1인 음수/양수 imm에서도 alu_control이 ALU_SUB가 아닌 ALU_ADD로 유지되어야 함(RV32I_CPU.sv:147). 또한 imm12 부호 비트(instr[31])의 20비트 부호 확장 경계(-2048/+2047) 검증 필수.",
        "imm=0, +1, -1(bit30=1), +2047(0x7FF, bit30=1), -2048(0x800); INT_MAX+1, INT_MIN+(-1) 인가",
        "bit30=1이어도 SUB가 아닌 ADD로 동작하며 32-bit sign-extended 덧셈 결과 일치",
        "rv32i_alu_i_test / rv32i_alu_i_directed_seq", "UVM Scb", "COV_ALU_I", "Not Run"
    ),
    (
        "TC_ALU_I_002", "I-type", "SLTI (Signed Imm 비교)", "P0",
        "SLTI의 12-bit 부호 확장 immediate와 rs1의 signed 비교 검증",
        "[RV32I ISA Spec 근거] imm12가 32-bit로 sign-extend된 뒤 signed 비교가 수행되어야 함. 음수 imm(-1, -2048)이 zero-extend(0xFFF)되는 설계 실수가 흔하므로 음수/양수 교차 경계 검증 필수.",
        "SLTI: (-1 vs 0), (INT_MAX vs -1), (-2048 vs -2048), (INT_MIN vs -2048), (0 vs 2047)",
        "1, 0, 0, 1, 1 출력",
        "rv32i_alu_i_test / rv32i_alu_i_directed_seq", "UVM Scb", "COV_ALU_I", "Not Run"
    ),
    (
        "TC_ALU_I_003", "I-type", "SLTIU (Sign-Ext 후 Unsigned 비교)", "P0",
        "SLTIU에서 imm이 먼저 sign-extend된 후 unsigned 비교되는지 검증",
        "[RV32I ISA 핵심 트랩 근거] RV32I §2.4.1은 SLTIU도 imm12를 먼저 32-bit sign-extend한 다음 unsigned 비교하도록 규정함(예: imm=-1 -> 0xFFFF_FFFF). 또한 SLTIU rd, rs1, 1은 컴파일러의 SEQZ(rs1==0) 구현 패턴이므로 반드시 검증해야 함.",
        "SLTIU: (0 vs -1), (0xFFFF_FFFF vs -1), (0x7FFF_FFFF vs -1), (0 vs 1), (1 vs 1)",
        "1, 0, 1, 1, 0 출력",
        "rv32i_alu_i_test / rv32i_alu_i_directed_seq", "UVM Scb", "COV_ALU_I", "Not Run"
    ),
    (
        "TC_ALU_I_004", "I-type", "XORI (NOT 패턴 포함)", "P0",
        "XORI sign-extended imm 연산 및 XORI rd, rs1, -1(bitwise NOT) 검증",
        "[RV32I ISA Spec 근거] RISC-V에는 별도 NOT 명령어가 없고 XORI rd, rs1, -1로 32-bit 전체 비트 반전을 구현함. imm=-1이 0x0000_0FFF가 아닌 0xFFFF_FFFF로 sign-extend되는지 확인이 필수적임.",
        "XORI: (0x7FFF_FFFF ^ -1), (0xAAAA_AAAA ^ 0x555), (0x1234_5678 ^ 0), (0x0 ^ -2048)",
        "0x8000_0000, 0xAAAA_AFFF, 0x1234_5678, 0xFFFF_F800 출력",
        "rv32i_alu_i_test / rv32i_alu_i_directed_seq", "UVM Scb", "COV_ALU_I", "Not Run"
    ),
    (
        "TC_ALU_I_005", "I-type", "ORI (Sign-Ext OR)", "P0",
        "ORI의 음수/양수 imm sign-extension이 상위 20비트에 정확히 반영되는지 검증",
        "[RV32I ISA Spec 근거] 논리 I-type(ORI/ANDI/XORI)도 x86/MIPS와 달리 zero-extend가 아닌 sign-extend를 사용함. rs1=0과 imm=-2048 조합으로 상위 20비트가 1로 채워지는지(0xFFFF_F800) 직접 입증해야 함.",
        "ORI: (0 | -2048), (0 | 2047), (0x1234_0000 | 0x567)",
        "0xFFFF_F800, 0x0000_07FF, 0x1234_0567 출력",
        "rv32i_alu_i_test / rv32i_alu_i_directed_seq", "UVM Scb", "COV_ALU_I", "Not Run"
    ),
    (
        "TC_ALU_I_006", "I-type", "ANDI (양수/음수 비트 마스크)", "P0",
        "ANDI에서 양수 imm은 상위 20비트를 0으로, 음수 imm은 상위 20비트를 보존하는지 검증",
        "[RV32I ISA Spec 근거] ANDI는 주소 정렬(ANDI rd, rs1, -4 / -16)과 하위 비트 추출(ANDI rd, rs1, 0xFF)에 광범위하게 쓰임. 음수 imm sign-extend 실패 시 상위 20비트 주소가 0으로 날아가는 치명적 오류 발생.",
        "ANDI: (0xFFFF_FFFF & 2047), (0x1234_5678 & -16), (0xFFFF_FFFF & 0), (0x1234_5678 & -1)",
        "0x0000_07FF, 0x1234_5670, 0x0000_0000, 0x1234_5678 출력",
        "rv32i_alu_i_test / rv32i_alu_i_directed_seq", "UVM Scb", "COV_ALU_I", "Not Run"
    ),
    (
        "TC_ALU_I_007", "I-type", "SLLI (shamt 0~31)", "P0",
        "SLLI shamt=0, 1, 16, 31 경계값 검증",
        "[RV32I ISA Spec 근거] I-type 시프트는 imm[4:0](=instr[24:20])을 shamt로 사용하며 imm[11:5]=0임. 경계값 0(무변화)과 31(최대 시프트)에서 비트 손실 및 오버시프트가 없음을 검증해야 함.",
        "SLLI: (0xFFFF_FFFF << 0), (1 << 31), (0x1234_5678 << 16), (0x8000_0001 << 1)",
        "0xFFFF_FFFF, 0x8000_0000, 0x5678_0000, 0x0000_0002 출력",
        "rv32i_alu_i_test / rv32i_shift_bnd_seq", "UVM Scb", "COV_SHIFT", "Not Run"
    ),
    (
        "TC_ALU_I_008", "I-type", "SRLI (shamt 0~31, 0-fill)", "P0",
        "SRLI shamt=0, 1, 16, 31 및 MSB=1 입력 시 논리 0 채움 검증",
        "[RTL 디코딩 근거] func3=101에서 instr[30]=0일 때 SRLI로 디코딩되어야 함. MSB=1인 0x8000_0000을 시프트하여 SRAI와 오인되지 않고 상위 비트가 0으로 채워지는지 검증 필수.",
        "SRLI: (0x8000_0000 >> 0, 1, 31), (0xFFFF_FFFF >> 16)",
        "0x8000_0000, 0x4000_0000, 0x0000_0001, 0x0000_FFFF 출력",
        "rv32i_alu_i_test / rv32i_shift_bnd_seq", "UVM Scb", "COV_SHIFT", "Not Run"
    ),
    (
        "TC_ALU_I_009", "I-type", "SRAI (shamt 0~31, Sign-fill)", "P0",
        "SRAI 음수/양수 입력 산술 시프트 및 shamt=0(imm12=0x400) 경계 검증",
        "[RTL/ISA 핵심 근거] SRAI는 imm[11:5]=7'b010_0000(bit30=1)이므로 imm12 전체 값은 0x400+shamt임. alu가 shamt=alu_1[4:0]로 상위 비트(0x400)를 정확히 마스킹하지 않으면 shamt=0에서도 오동작하므로 shamt=0과 31 경계가 필수 검증 대상임.",
        "SRAI: (0x8000_0000 >>> 0, 1, 31), (0x7FFF_FFFF >>> 1, 31)",
        "0x8000_0000, 0xC000_0000, 0xFFFF_FFFF; 양수: 0x3FFF_FFFF, 0x0000_0000",
        "rv32i_alu_i_test / rv32i_shift_bnd_seq", "UVM Scb", "COV_SHIFT", "Not Run"
    ),

    # 5. Store (S-type: SB, SH, SW)
    (
        "TC_MEM_S_001", "Store", "SW (Little-Endian Word Store)", "P0",
        "SW 실행 시 32-bit 데이터가 Little-Endian 바이트 순서로 정확히 저장되는지 검증",
        "[RV32I ISA Spec 근거] RV32I §2.6은 Little-Endian 메모리 모델을 기본으로 함. 4바이트 모두 서로 다른 값(0x1234_5678)을 저장하고 개별 바이트를 검사해야 Big/Little Endian 뒤바뀜 오류를 즉시 식별할 수 있음.",
        "SW x10, 0(x2) (x10=0x1234_5678, x2=0x10) 실행 후 DMEM[0x10..0x13] 확인",
        "M[0x10]=0x78, M[0x11]=0x56, M[0x12]=0x34, M[0x13]=0x12 (dwe=1, mem_control=SW)",
        "rv32i_mem_test / rv32i_store_seq", "UVM Scb + SVA_003", "COV_MEM_S", "Not Run"
    ),
    (
        "TC_MEM_S_002", "Store", "SH (Halfword Store & 인접 보존)", "P0",
        "SH 실행 시 하위 16-bit만 Little-Endian 기록되고 같은 워드 내 인접 2바이트가 보존되는지 검증",
        "[RTL 메모리 무결성 근거] DATA_MEMORY는 8-bit 배열에 daddr, daddr+1을 개별 기록함. SH가 실수로 4바이트를 덮어쓰거나 상위 16비트를 쓰지 않는지 확인하기 위해 기존 워드가 채워진 상태에서 부분 덮어쓰기 검증이 필수임.",
        "M[0x20..0x23]=0xAABB_CCDD 선기록 후 SH x11(0x1122_3344)을 offset +0 및 +2에 각각 수행",
        "offset +0 후: M[0x20..0x23]={0xAA,0xBB,0x33,0x44}; offset +2 후: M[0x22..0x23]만 갱신",
        "rv32i_mem_test / rv32i_store_seq", "UVM Scb", "COV_MEM_S", "Not Run"
    ),
    (
        "TC_MEM_S_003", "Store", "SB (Byte Store & 인접 보존)", "P0",
        "SB 실행 시 하위 8-bit만 지정 주소에 기록되고 워드 내 나머지 3바이트가 보존되는지 검증",
        "[RTL 바이트 레인 독립성 근거] 바이트 단위 쓰기 시 인접 바이트 손상(Byte-enable 누락) 및 상위 24비트 데이터 누출 여부를 4개 바이트 레인(addr%4 = 0,1,2,3) 전부에 대해 검증해야 함.",
        "M[0x30..0x33]=0x7FFF_FFFF 선기록 후 offset +0, +1, +2, +3에 각각 다른 값으로 SB 수행 후 LW로 확인",
        "매 SB마다 정확히 지정된 1바이트만 갱신되고 나머지 3바이트는 100% 보존",
        "rv32i_mem_test / rv32i_store_seq", "UVM Scb", "COV_MEM_S", "Not Run"
    ),
    (
        "TC_MEM_S_004", "Store", "Store 양수/음수 Offset 계산", "P0",
        "S-type 분산 immediate({instr[31:25], instr[11:7]})의 부호 확장 및 유효 주소 계산 검증",
        "[RTL ImmGen 근거] S-type은 I-type과 달리 imm이 instr[31:25]와 instr[11:7] 두 구간으로 분리됨(imm_extends L383). 양수/0/음수 오프셋을 모두 인가해야 두 비트 필드의 조합 및 부호 확장 오류를 잡아낼 수 있음.",
        "base x26=128 기준 offset=-4, -1, 0, +4, +127로 SW/SH/SB 실행",
        "daddr == 124, 127, 128, 132, 255 계산 및 해당 DMEM 주소에 정확한 데이터 기록",
        "rv32i_mem_test / rv32i_store_seq", "UVM Scb", "COV_MEM_S", "Not Run"
    ),
    (
        "TC_MEM_S_005", "Store", "DMEM 주소 경계 (0x00, 0xFC~0xFF)", "P1",
        "DATA_MEMORY(256B: 0~255)의 최저 주소(0) 및 최고 유효 주소(252~255) 쓰기 검증",
        "[RTL 배열 크기 경계 근거] DATA_MEMORY.sv:20은 256바이트([0:255])로 제한됨. Off-by-one 인덱싱 오류가 발생하기 쉬운 시작 주소(0..3)와 끝 주소(SW=252, SH=254, SB=255)의 경계 동작을 반드시 확인해야 함.",
        "addr=0 SW, addr=252 SW, addr=254 SH, addr=255 SB 실행 후 Read-back",
        "M[0..3], M[252..255] 정상 기록 및 주소 wrap/오염 없음",
        "rv32i_mem_test / rv32i_mem_bnd_seq", "UVM Scb", "COV_MEM_BND", "Not Run"
    ),
    (
        "TC_MEM_S_006", "Store", "Unaligned Store 동작 확인", "P2",
        "비정렬 주소(addr%4 != 0)에 대한 SH/SW 실행 시 RTL 구현 사양대로 동작하는지 확인",
        "[RTL 특이 사양 명문화 근거] RV32I는 비정렬 접근의 하드웨어 지원 또는 예외 발생을 구현 정의로 둠. 본 RTL은 byte 배열 직접 인덱싱(daddr+k)으로 예외 없이 비정렬 접근을 지원하므로 실제 동작을 확인·문서화할 필요가 있음.",
        "addr=0x41(홀수)에 SH, addr=0x45(비4배수)에 SW 실행 후 개별 바이트 로드 확인",
        "M[0x41..0x42] 및 M[0x45..0x48]에 예외 없이 Little-Endian 기록 일치",
        "rv32i_mem_test / rv32i_mem_unaligned_seq", "UVM Scb", "COV_MEM_ALIGN", "Not Run"
    ),

    # 6. Load (IL-type: LB, LH, LW, LBU, LHU)
    (
        "TC_MEM_L_001", "Load", "LW (Little-Endian Word Load)", "P0",
        "LW 실행 시 4바이트가 Little-Endian으로 조합되어 rd에 정확히 로드되는지 검증",
        "[RV32I ISA Spec 근거] SW로 기록된 4바이트 워드를 LW로 복원할 때 바이트 순서({M[a+3],M[a+2],M[a+1],M[a]}) 및 wb_src=3'd1 MUX 경로 정합성을 검증해야 함.",
        "M[0x10..0x13]에 0x8000_0000, 0x7FFF_FFFF, 0x1234_5678 기록 후 LW 실행",
        "rd에 0x8000_0000, 0x7FFF_FFFF, 0x1234_5678 정확히 로드",
        "rv32i_mem_test / rv32i_load_seq", "UVM Scb", "COV_MEM_L", "Not Run"
    ),
    (
        "TC_MEM_L_002", "Load", "LB (Signed Byte Load)", "P0",
        "LB 실행 시 바이트의 MSB(bit7)에 따라 32-bit 부호 확장이 정확히 수행되는지 검증",
        "[RTL 캐스팅 검증 근거] DATA_MEMORY.sv:66은 32'(signed'(data_mem[daddr]))로 부호 확장을 수행함. 0x80(최소 음수 -128), 0xFF(-1), 0x7F(최대 양수 +127), 0x00 경계값으로 bit7 부호 경계 오류를 반드시 검증해야 함.",
        "4개 바이트 오프셋(+0,+1,+2,+3)에 0x80, 0xFF, 0x7F, 0x00 저장 후 각각 LB 실행",
        "0xFFFF_FF80, 0xFFFF_FFFF, 0x0000_007F, 0x0000_0000 로드",
        "rv32i_mem_test / rv32i_load_seq", "UVM Scb", "COV_MEM_L", "Not Run"
    ),
    (
        "TC_MEM_L_003", "Load", "LBU (Unsigned Byte Load)", "P0",
        "LBU 실행 시 MSB=1 바이트도 상위 24비트가 0으로 제로 확장되는지 검증",
        "[RV32I ISA Spec 근거] LB(func3=000)와 LBU(func3=100)는 func3[2] 1비트 차이임. 0x80/0xFF 같은 MSB=1 데이터로 검증해야 LBU가 실수로 sign-extend되는 버그를 검출할 수 있음.",
        "0x80, 0xFF, 0xAA, 0x00이 저장된 각 바이트 오프셋에서 LBU 실행",
        "0x0000_0080, 0x0000_00FF, 0x0000_00AA, 0x0000_0000 로드",
        "rv32i_mem_test / rv32i_load_seq", "UVM Scb", "COV_MEM_L", "Not Run"
    ),
    (
        "TC_MEM_L_004", "Load", "LH (Signed Halfword Load)", "P0",
        "LH 실행 시 2바이트 Little-Endian 조립 및 bit15 기준 부호 확장 검증",
        "[RTL/ISA 근거] LH는 {data_mem[daddr+1], data_mem[daddr]}의 bit15를 부호 비트로 확장해야 함. 0x0080(하위 바이트 MSB=1이지만 16-bit 양수)과 0x8000(16-bit 음수)을 함께 테스트해야 바이트 순서 또는 bit7 오판 버그를 잡을 수 있음.",
        "0x8000, 0xFFFF, 0x7FFF, 0x0080을 Little-Endian으로 저장 후 LH 실행",
        "0xFFFF_8000, 0xFFFF_FFFF, 0x0000_7FFF, 0x0000_0080 로드",
        "rv32i_mem_test / rv32i_load_seq", "UVM Scb", "COV_MEM_L", "Not Run"
    ),
    (
        "TC_MEM_L_005", "Load", "LHU (Unsigned Halfword Load)", "P0",
        "LHU 실행 시 bit15=1 하프워드도 상위 16비트가 0으로 제로 확장되는지 검증",
        "[RV32I ISA Spec 근거] LH(func3=001)와 LHU(func3=101) 디코딩 구분 및 0x8000/0xFFFF 입력 시 부호 확장이 발생하지 않음을 검증해야 함.",
        "0x8000, 0xFFFF, 0x7FFF, 0x0000 저장 후 LHU 실행",
        "0x0000_8000, 0x0000_FFFF, 0x0000_7FFF, 0x0000_0000 로드",
        "rv32i_mem_test / rv32i_load_seq", "UVM Scb", "COV_MEM_L", "Not Run"
    ),
    (
        "TC_MEM_L_006", "Load", "Load 음수/양수 Offset & 경계 주소", "P0",
        "IL-type 12-bit signed offset 주소 계산 및 DMEM 시작(0)/끝(252~255) 로드 검증",
        "[RTL/ISA 근거] 스택 프레임/구조체 접근 시 음수 오프셋(예: -4(fp))과 메모리 끝단 접근이 빈번함. IL-type imm12 부호 확장 및 256B 배열 경계에서의 정상 로드를 검증해야 함.",
        "base=128에서 offset=-4,-2,-1,0,+4 로드; base=0에서 addr=0, 252(LW), 254(LH), 255(LB) 로드",
        "모든 유효 주소의 메모리 값과 rd 로드 값 100% 일치",
        "rv32i_mem_test / rv32i_mem_bnd_seq", "UVM Scb", "COV_MEM_BND", "Not Run"
    ),
    (
        "TC_MEM_L_007", "Load", "Store-to-Load Back-to-Back", "P0",
        "Cycle N에서 Store 후 바로 다음 Cycle N+1에서 동일 주소 Load 시 최신 데이터 읽기 검증",
        "[Single-Cycle 메모리 타이밍 근거] DATA_MEMORY는 동기 쓰기(posedge clk) + 조합 읽기(always_comb) 구조임. Store 직후 다음 사이클의 Load가 이전 값(stale)이나 X가 아닌 직전 posedge에 기록된 최신 값을 정확히 읽는지 확인 필수.",
        "SW x5, 0(x2) -> 직후 사이클 LW x6, 0(x2) -> 직후 SB x7, 1(x2) -> 직후 LW x8, 0(x2)",
        "x6 == x5; x8 == (x5의 byte1만 x7[7:0]으로 교체된 최신 32-bit 값)",
        "rv32i_mem_test / rv32i_st2ld_b2b_seq", "UVM Scb", "COV_HAZARD", "Not Run"
    ),

    # 7. Branch (B-type: BEQ, BNE, BLT, BGE, BLTU, BGEU)
    (
        "TC_BR_001", "Branch", "BEQ (Taken / Not-Taken)", "P0",
        "BEQ 동일값(Taken) 및 상이값(Not-Taken) 분기 판정 및 PC 갱신 검증",
        "[RTL/ISA 근거] pc_src = b_taken & branch 경로 검증의 기본. Taken 시 스킵 대상 명령어가 실행되지 않고(PC+imm_b), Not-Taken 시 PC+4로 진행됨을 양쪽 분기 모두 확인해야 비교기 고착 오류를 차단할 수 있음.",
        "BEQ: (1==1, 0==0, -1==-1) -> Taken(+8, 스킵 마커 배치); (1==-1, 0==1) -> Not-Taken(+4)",
        "Taken: PC=PC+8 (마커 미실행); Not-Taken: PC=PC+4",
        "rv32i_branch_test / rv32i_branch_all_seq", "UVM Scb", "COV_BR", "Not Run"
    ),
    (
        "TC_BR_002", "Branch", "BNE (Taken / Not-Taken)", "P0",
        "BNE 상이값(Taken) 및 동일값(Not-Taken) 분기 검증",
        "[RV32I ISA Spec 근거] BEQ(func3=000)의 논리 반전 조건(func3=001) 검증. 루프 종료 조건에 가장 빈번하게 쓰이며, 부호만 다른 값(0 vs 0x8000_0000)이나 최상위 1비트만 다른 값도 상이함으로 정확히 판정해야 함.",
        "BNE: (1!=-1), (0!=0x8000_0000) -> Taken; (1!=1), (-1!=-1) -> Not-Taken",
        "Taken: PC=PC+imm_b; Not-Taken: PC=PC+4",
        "rv32i_branch_test / rv32i_branch_all_seq", "UVM Scb", "COV_BR", "Not Run"
    ),
    (
        "TC_BR_003", "Branch", "BLT (Signed Taken / Not-Taken / Equal)", "P0",
        "BLT signed 비교(음수<양수, INT_MIN<INT_MAX, 동일값 Not-Taken) 검증",
        "[RTL 부호 비교 근거] alu.sv:569의 $signed(alu_0) < $signed(alu_1) 검증. Unsigned 비교(BLTU)와 혼동 시 -1 < +1이 Not-Taken이 되고, <= 오구현 시 동일값에서 Taken이 되므로 부호 반대쌍과 동일값을 반드시 모두 검증해야 함.",
        "BLT: (-1<1)->T, (INT_MIN<INT_MAX)->T, (1<-1)->N, (1<1)->N, (-1<-1)->N",
        "Signed strict < 조건일 때만 Taken, 그 외 Not-Taken",
        "rv32i_branch_test / rv32i_branch_all_seq", "UVM Scb", "COV_BR", "Not Run"
    ),
    (
        "TC_BR_004", "Branch", "BGE (Signed Taken / Not-Taken / Equal)", "P0",
        "BGE signed 비교(양수>=음수, 동일값 Taken 경계, 음수>=양수 Not-Taken) 검증",
        "[RV32I ISA 경계 근거] BGE는 Equal(rs1 == rs2)일 때 Taken이어야 함. '>'로 잘못 구현하면 동일값 경계에서 분기 누락이 발생하므로 Equal 케이스를 독립적으로 검증해야 함.",
        "BGE: (1>=-1)->T, (1>=1)->T, (INT_MIN>=INT_MIN)->T, (-1>=1)->N, (INT_MIN>=INT_MAX)->N",
        "Signed >= 조건(동일값 포함)에서 Taken, < 조건에서 Not-Taken",
        "rv32i_branch_test / rv32i_branch_all_seq", "UVM Scb", "COV_BR", "Not Run"
    ),
    (
        "TC_BR_005", "Branch", "BLTU (Unsigned Taken / Not-Taken / Equal)", "P0",
        "BLTU unsigned 비교(0xFFFF_FFFF > 1, 0x8000_0000 > 0x7FFF_FFFF) 검증",
        "[RV32I ISA Spec 근거] 주소 범위 검사 및 unsigned 루프에 사용되는 BLTU(func3=110)가 BLT(func3=100)와 달리 부호 없는 크기로 비교됨을 MSB=1 경계값으로 검증해야 함.",
        "BLTU: (1 < 0xFFFF_FFFF)->T, (0x7FFF_FFFF < 0x8000_0000)->T, (0xFFFF_FFFF < 1)->N, (1 < 1)->N",
        "Unsigned strict < 조건일 때만 Taken, 그 외 Not-Taken",
        "rv32i_branch_test / rv32i_branch_all_seq", "UVM Scb", "COV_BR", "Not Run"
    ),
    (
        "TC_BR_006", "Branch", "BGEU (Unsigned Taken / Not-Taken / Equal)", "P0",
        "BGEU unsigned 비교(0xFFFF_FFFF >= 1, 동일값 Taken) 검증",
        "[RV32I ISA Spec 근거] Unsigned >= 조건(func3=111)에서 0xFFFF_FFFF >= 1 (Taken) 및 동일값(Taken), 1 >= 0xFFFF_FFFF (Not-Taken) 3가지 영역을 모두 검증해야 함.",
        "BGEU: (0xFFFF_FFFF >= 1)->T, (0x8000_0000 >= 0x7FFF_FFFF)->T, (1 >= 1)->T, (1 >= 0xFFFF_FFFF)->N",
        "Unsigned >= 조건(동일값 포함)에서 Taken, < 조건에서 Not-Taken",
        "rv32i_branch_test / rv32i_branch_all_seq", "UVM Scb", "COV_BR", "Not Run"
    ),
    (
        "TC_BR_007", "Branch", "B-type 음수 Offset (Backward Loop)", "P0",
        "B-type 13-bit 음수 오프셋(imm[12]=1)을 이용한 역방향 루프 분기 검증",
        "[RTL ImmGen 근거] 모든 반복문(for/while)은 B-type 음수 오프셋으로 구현됨. imm[12](instr[31])의 부호 확장이 누락되면 음수 점프가 양수 대점프로 오작동하여 PC가 ROM 범위를 이탈함.",
        "x5=5 초기화 후 루프 내에서 ADDI x5,x5,-1; BNE x5,x0,-4 (또는 -8) 반복 실행",
        "정확히 5회 반복 후 x5==0 시점에 Not-Taken으로 루프 정상 탈출",
        "rv32i_branch_test / rv32i_branch_loop_seq", "UVM Scb", "COV_BR_OFF", "Not Run"
    ),
    (
        "TC_BR_008", "Branch", "B-type 분산 imm 비트 개별 검증", "P1",
        "B-type의 분산 인코딩 비트(imm[12], imm[11], imm[10:5], imm[4:1]) 배선 오류 검증",
        "[RTL 배선 실수 다발 근거] B-type은 imm[11]이 instr[7]에, imm[12]가 instr[31]에 떨어져 있어(RV32I_CPU.sv:393) 비트 순서 뒤바뀜 버그가 가장 흔히 발생함. 작은 오프셋(+8)만 테스트하면 imm[10:5]와 imm[11] 비트가 0이라 결함이 숨어있으므로 각 비트 필드를 1로 토글하는 오프셋 검증이 필수임.",
        "offset = +4, +8, +16, +32, +64, +128, -4, -16 등 imm[4:1], imm[10:5], imm[11], imm[12]를 각각 활성화하는 분기 실행",
        "모든 오프셋에서 정확한 타겟 PC로 분기 (imm_extend 값과 Scoreboard 100% 일치)",
        "rv32i_branch_test / rv32i_branch_imm_bits_seq", "UVM Scb", "COV_BR_OFF", "Not Run"
    ),

    # 8. U-type (LUI, AUIPC)
    (
        "TC_U_001", "U-type", "LUI (상위 20-bit 경계값)", "P0",
        "LUI의 상위 20-bit 로드, 하위 12-bit 0 클리어 및 기존 레지스터 덮어쓰기 검증",
        "[RV32I ISA Spec 근거] LUI는 32-bit 상수 생성의 기반이며 하위 12비트를 반드시 0으로 채워야 함. 기존에 0이 아닌 값이 들어있는 레지스터에 LUI 0x00000 실행 시 하위 12비트에 잔존 값이 남지 않는지 확인 필수.",
        "비영(non-zero) 레지스터에 LUI imm20 = 0x80000, 0xFFFFF, 0x00001, 0x00000 및 rd=x0 실행",
        "0x8000_0000, 0xFFFF_F000, 0x0000_1000, 0x0000_0000 (x0는 0 유지)",
        "rv32i_u_jump_test / rv32i_u_type_seq", "UVM Scb", "COV_U", "Not Run"
    ),
    (
        "TC_U_002", "U-type", "AUIPC (PC + imm20<<12)", "P0",
        "AUIPC의 현재 PC 기준 상대 주소 계산 및 32-bit wrap-around 검증",
        "[RV32I ISA Spec 근거] AUIPC는 PIC(Position-Independent Code) 및 장거리 JALR 베이스 주소 계산에 필수임. PC_ALU_1(pc + imm_extend)과 DATA_MEM_MUX(wb_src=3'd3) 경로가 PC+4가 아닌 '현재 PC'를 더하는지 검증해야 함.",
        "PC != 0 위치에서 AUIPC imm20 = 0x00000, 0x00001, 0xFFFFF(-0x1000 wrap), 0x80000 실행",
        "rd == PC_curr + {imm20, 12'b0} (32-bit 모듈러 덧셈 일치)",
        "rv32i_u_jump_test / rv32i_u_type_seq", "UVM Scb", "COV_U", "Not Run"
    ),
    (
        "TC_U_003", "U-type", "LUI + ADDI 32-bit 상수 조합 (li)", "P1",
        "컴파일러 32-bit 즉시값 생성 관용구(하위 bit11=0 일반 및 bit11=1 +1 보정) 검증",
        "[컴파일러 ABI 활용 근거] RISC-V에서 임의의 32-bit 상수는 LUI+ADDI 쌍으로 로드하며, 하위 12비트의 bit11=1일 때 ADDI가 음수로 부호 확장되므로 LUI에 +1 보정을 가함. 두 명령어 연속 실행 정합성을 검증해야 실제 C 컴파일 코드 실행을 보장할 수 있음.",
        "LUI x18, 0x12345 + ADDI x18, x18, 0x678; LUI x19, 0x12346 + ADDI x19, x19, -1348(0xABC)",
        "x18 == 0x1234_5678, x19 == 0x1234_5ABC",
        "rv32i_u_jump_test / rv32i_u_type_seq", "UVM Scb", "COV_U", "Not Run"
    ),

    # 9. Jump (JAL, JALR)
    (
        "TC_JMP_001", "Jump", "JAL Forward / Backward Jump & Link", "P0",
        "JAL 전방/후방 무조건 점프 및 링크 레지스터(rd = PC + 4) 저장 검증",
        "[RV32I ISA Spec 근거] JAL은 함수 호출(rd=x1)과 무조건 점프(rd=x0) 양쪽에 사용됨. PC 갱신(PC+imm_j)과 링크 저장(PC+4, wb_src=3'd4)이 동일 사이클에 상호 간섭 없이 정확히 수행되어야 함.",
        "JAL x1, +8 (스킵 마커 확인); JAL x10, -8 (역방향 점프); JAL x0, +12 (링크 미저장 점프)",
        "다음 PC == PC + sext(imm_j), rd == PC + 4 (rd=x0일 때는 x0=0 유지)",
        "rv32i_u_jump_test / rv32i_jump_seq", "UVM Scb", "COV_JMP", "Not Run"
    ),
    (
        "TC_JMP_002", "Jump", "JAL 분산 imm 비트 개별 검증", "P1",
        "JAL 21-bit 분산 오프셋 비트(imm[20], imm[19:12], imm[11], imm[10:1], 0) 배선 검증",
        "[RTL 배선 실수 다발 근거] JAL의 immediate는 RV32I 중 가장 복잡하게 재배치됨({instr[31], instr[19:12], instr[20], instr[30:21], 1'b0}, RV32I_CPU.sv:406). 소규모 점프만으로는 imm[11](instr[20]) 및 imm[19:12] 배선 오류를 찾을 수 없으므로 각 필드를 활성화하는 오프셋 검증이 필수임.",
        "offset = +4, +8, +16, +64, +256, +2048(imm[11]=1), -4, -12 등 다양한 오프셋으로 JAL 실행 (Core UVM 가상 IMEM 활용)",
        "모든 오프셋에서 정확한 타겟 PC로 점프 및 rd == PC + 4 일치",
        "rv32i_u_jump_test / rv32i_jal_imm_bits_seq", "UVM Scb", "COV_JMP", "Not Run"
    ),
    (
        "TC_JMP_003", "Jump", "JALR 양수/음수 Offset & Link", "P0",
        "JALR 간접 점프(rs1 + sext(imm_i)) 및 링크(rd = PC + 4) 저장 검증",
        "[RV32I ISA Spec 근거] JALR은 함수 복귀(JALR x0, 0(x1)), 함수 포인터 호출, switch-case 점프 테이블에 필수임. jal_src=1 & jalr_src=1 & alu_src=1 동시 제어 경로와 양수/음수 오프셋 계산을 모두 검증해야 함.",
        "AUIPC로 base 설정 후 JALR x6, +12(x5), JALR x7, -8(x5), JALR x0, 0(x1) 실행",
        "다음 PC == (rs1 + sext(imm_i)) & ~1, rd == PC + 4",
        "rv32i_u_jump_test / rv32i_jump_seq", "UVM Scb + SVA_006", "COV_JMP", "Not Run"
    ),
    (
        "TC_JMP_004", "Jump", "JALR 홀수 타겟 주소 LSB 마스킹", "P0",
        "rs1 + imm_i 결과가 홀수일 때 타겟 PC의 bit[0]가 0으로 클리어되는지 검증",
        "[RV32I ISA Spec 필수 조항 근거] RV32I §2.5는 JALR 타겟 주소 계산 시 최하위 비트(bit[0])를 반드시 0으로 설정하도록 명시함(RV32I_CPU.sv:349 JALR_MUX {alu_result[31:1], 1'b0}). 짝수 주소만 테스트하면 LSB 마스킹 로직이 빠져 있어도 통과하므로 홀수 주소 인가가 필수임.",
        "(rs1=짝수, imm=홀수 33), (rs1=홀수 0x1B9, imm=0), (rs1=홀수, imm=음수 짝수) 조합으로 JALR 실행",
        "모든 케이스에서 다음 PC[0] == 1'b0 (SVA_006 0 Error) 및 (rs1+imm)&~1과 일치",
        "rv32i_u_jump_test / rv32i_jalr_corner_seq", "UVM Scb + SVA_006", "COV_JMP_ODD", "Not Run"
    ),
    (
        "TC_JMP_005", "Jump", "JALR Self-Overwrite (rd == rs1)", "P0",
        "JALR x5, offset(x5)처럼 링크 대상(rd)과 베이스(rs1)가 동일한 레지스터일 때 정상 동작 검증",
        "[RV32I ISA 코너 케이스 근거] RV32I §2.5는 rd == rs1인 JALR이 기존 rs1 값으로 타겟 주소를 계산한 뒤 rd에 PC+4를 덮어쓰도록 규정함. 기존 TB에는 이 케이스가 누락되어 있으며, 동시 R/W 시 주소 손상 여부를 반드시 검증해야 함.",
        "x5=0x100 설정 후 PC=0x040에서 JALR x5, 0x10(x5) 실행",
        "다음 PC == 0x110 (기존 x5=0x100 기반), 실행 후 x5 == 0x044 (PC+4 저장)",
        "rv32i_u_jump_test / rv32i_jalr_corner_seq", "UVM Scb", "COV_JMP_SELF", "Not Run"
    ),
    (
        "TC_JMP_006", "Jump", "JAL + JALR 중첩 함수 호출/복귀", "P1",
        "링크 레지스터(x1)를 DMEM 스택에 save/restore하며 2단계 서브루틴 호출/복귀 검증",
        "[실제 SW 호출 규약 근거] 단일 점프가 성공하더라도 JAL -> SW x1 -> JAL -> JALR -> LW x1 -> JALR 흐름에서 반환 주소 저장/복원이 정확해야 실제 C 함수 호출이 가능함.",
        "main -> JAL x1, funcA -> SW x1, 0(x2) -> JAL x1, funcB -> JALR x0, 0(x1) -> LW x1, 0(x2) -> JALR x0, 0(x1)",
        "main 복귀 지점으로 정확히 귀환하고 함수 반환값(x10) 일치",
        "rv32i_u_jump_test / rv32i_call_ret_seq", "UVM Scb", "COV_JMP", "Not Run"
    ),

    # 10. Datapath / Control / Back-to-Back
    (
        "TC_DP_001", "Datapath/Ctrl", "Control Unit 전체 Opcode 디코딩", "P0",
        "9개 지원 Opcode별 모든 제어 신호 출력이 진리표와 100% 일치하는지 검증",
        "[RTL 핵심 블록 근거] control_unit의 단일 제어 비트 오류(예: alu_src, wb_src, dwe)는 여러 명령어에 복합 장애를 유발함. 9개 Opcode 및 func3/func7 조합 전수에 대해 SVA 및 Scoreboard로 제어 신호 배타성과 정확성을 직접 검증해야 함.",
        "9종 Opcode(R, I, IL, S, B, UL, LA, JAL, JALR) 및 전체 func3/func7 조합 순차 인가",
        "03_Interface_Spec 제어 신호 진리표와 100% 일치, SVA_003~005 0 Error",
        "rv32i_dp_ctrl_test / rv32i_ctrl_decode_seq", "UVM Scb + SVA_003~005", "COV_CTRL", "Not Run"
    ),
    (
        "TC_DP_002", "Datapath/Ctrl", "연속 RAW 의존성 (Back-to-Back)", "P0",
        "매 사이클 이전 명령어 결과를 바로 다음 명령어 입력으로 사용하는 연쇄 데이터 의존성 검증",
        "[데이터패스 정합성 근거] 단일 명령어 개별 테스트는 통과해도 연속 사이클에서 RegFile 쓰기 직후 다음 사이클 조합 읽기, ALU->Store->Load->Branch 연쇄 경로에 타이밍/값 전파 이상이 없는지 검증해야 함.",
        "ADDI x1,x0,1 -> ADD x2,x1,x1 -> SLLI x3,x2,2 -> SUB x4,x3,x1 -> SW x4,0(x0) -> LW x5,0(x0) -> BNE x5,x0,+8",
        "매 사이클 지연 없이 최신 값이 전달되어 모든 중간/최종 레지스터 및 분기 결과 일치",
        "rv32i_dp_ctrl_test / rv32i_raw_chain_seq", "UVM Scb", "COV_HAZARD", "Not Run"
    ),
    (
        "TC_DP_003", "Datapath/Ctrl", "Load/ALU 직후 Branch 판정", "P1",
        "Load 또는 ALU로 갱신된 레지스터를 바로 다음 사이클 Branch 비교 피연산자로 사용 시 정확성 검증",
        "[실제 코드 패턴 근거] 조건문(if (*ptr == val))은 거의 항상 LW/SUB 직후 BEQ/BNE가 이어짐. Load 데이터패스(DMEM->WB->RegFile)에서 Branch 비교기(RegFile->ALU b_taken->PC_MUX)로의 연속 사이클 전파를 입증해야 함.",
        "LW x5, 0(x2) 직후 BEQ x5, x6, +8; SUB x7, x5, x6 직후 BNE x7, x0, +8 실행",
        "직전 사이클 로드/연산된 최신 값으로 정확한 Taken/Not-Taken 판정",
        "rv32i_dp_ctrl_test / rv32i_raw_chain_seq", "UVM Scb", "COV_HAZARD", "Not Run"
    ),
    (
        "TC_DP_004", "Datapath/Ctrl", "WB_SRC 5x1 MUX 전체 경로 전환", "P1",
        "DATA_MEM_MUX(wb_src = 0,1,2,3,4) 5개 입력 경로를 매 사이클 연속 전환 시 정확한 선택 검증",
        "[RTL MUX 커버리지 근거] data_path의 mux5x1(RV32I_CPU.sv:605)은 5개 쓰기 소스(ALU, DMEM, LUI, AUIPC, PC+4)를 다중화함. 연속 사이클 전환을 통해 select 인코딩 오류나 이전 사이클 값 잔존(latch)이 없음을 확인해야 함.",
        "ADD(0) -> LW(1) -> LUI(2) -> AUIPC(3) -> JAL(4) -> ADDI(0) 연속 실행",
        "매 사이클 선택된 소스의 값이 정확히 rd에 기록됨",
        "rv32i_dp_ctrl_test / rv32i_wb_mux_sweep_seq", "UVM Scb", "COV_MUX", "Not Run"
    ),

    # 11. Boundary & Negative Cases
    (
        "TC_NEG_001", "Boundary/Neg", "미지원/Illegal Opcode 처리", "P1",
        "미지원 Opcode(000_0000, 111_1111, FENCE 000_1111, SYSTEM 111_0011) 입력 시 안전 동작(NOP) 검증",
        "[안전성/방어 설계 근거] 예외(Trap)가 미구현된 본 RTL에서 미정의 Opcode가 입력될 때 control_unit의 default 분기(write_en=0, dwe=0, branch=0, jal_src=0)가 정상 동작하여 메모리나 레지스터를 파괴하지 않고 안전하게 통과(NOP)하는지 검증해야 함.",
        "opcode = 7'b000_0000, 7'b111_1111, 7'b000_1111(FENCE), 7'b111_0011(ECALL/EBREAK) 시퀀스 인가",
        "write_en=0, dwe=0, branch=0, jal_src=0 -> RegFile/DMEM 무변화, PC = PC + 4",
        "rv32i_neg_test / rv32i_illegal_op_seq", "UVM Scb + SVA_003/008", "COV_NEG", "Not Run"
    ),
    (
        "TC_NEG_002", "Boundary/Neg", "IL_type 미정의 func3 (011, 110, 111)", "P2",
        "Load opcode에서 미정의 func3 입력 시 DATA_MEMORY drdata latch 방지 및 X 미전파 검증",
        "[RTL 방어 로직 근거] DATA_MEMORY.sv:59에 latch 방지용 drdata='0 초기화가 있음. 미정의 func3 입력 시 X가 아닌 0이 출력되는지 확인하고, write_en=1로 rd=0이 기록되는 현 RTL 동작을 스펙으로 확인하기 위함.",
        "opcode=IL_type, func3=3'b011, 3'b110, 3'b111 명령어 인가",
        "drdata == 32'h0000_0000 (X 미전파), rd에 0 기록, PC = PC + 4",
        "rv32i_neg_test / rv32i_undef_func3_seq", "UVM Scb + SVA_008", "COV_NEG", "Not Run"
    ),
    (
        "TC_NEG_003", "Boundary/Neg", "S_type 미정의 func3 (011~111)", "P2",
        "Store opcode에서 미정의 func3 입력 시 기존 DMEM 데이터가 손상되지 않는지 검증",
        "[데이터 무결성 근거] S_type은 dwe=1이 인가되므로 DATA_MEMORY case문에 없는 func3(011~111) 입력 시 의도치 않은 바이트 덮어쓰기가 발생하지 않아야 함.",
        "M[0x10..0x13] 사전 기록 후 opcode=S_type, func3=3'b011~3'b111 실행",
        "case 미매칭으로 M[0x10..0x13] 기존 데이터 100% 보존",
        "rv32i_neg_test / rv32i_undef_func3_seq", "UVM Scb", "COV_NEG", "Not Run"
    ),
    (
        "TC_NEG_004", "Boundary/Neg", "B_type 미정의 func3 (010, 011)", "P2",
        "Branch opcode에서 미정의 func3 입력 시 b_taken=0으로 오분기하지 않는지 검증",
        "[제어 흐름 안전성 근거] alu.sv:564의 b_taken='0 기본값이 미정의 func3(010, 011)에서 정상 동작하여 임의 주소로 분기(폭주)하지 않음을 확인해야 함.",
        "opcode=B_type, func3=3'b010, 3'b011 (rs1==rs2 및 rs1!=rs2 조건 모두) 실행",
        "b_taken == 1'b0 -> PC = PC + 4 유지",
        "rv32i_neg_test / rv32i_undef_func3_seq", "UVM Scb", "COV_NEG", "Not Run"
    ),
    (
        "TC_NEG_005", "Boundary/Neg", "2-byte Aligned 분기/점프 동작 확인", "P2",
        "offset=2(halfword aligned, non-word aligned) 분기/점프 시 PC 및 IMEM 동작 확인",
        "[RTL 특이 사양 근거] RV32I(비C확장)는 4바이트 비정렬 PC 시 Instruction Address Misaligned 예외를 정의하나, 본 RTL은 예외 없이 PC[1:0]=2'b10을 유지하고 IMEM이 instr_addr[31:2]로 word-aligned fetch함. 동작 특성을 명시적으로 검증·기록해야 함.",
        "BEQ x0, x0, +2 및 JALR x1, 2(x0) 실행 후 PC 및 fetch 주소 확인",
        "PC == target (PC[1:0]==2'b10), IMEM은 instr_addr[31:2] 엔트리 fetch 확인 (예외 미발생)",
        "rv32i_neg_test / rv32i_unaligned_pc_seq", "UVM Scb + Waveform", "COV_NEG", "Not Run"
    ),
    (
        "TC_NEG_006", "Boundary/Neg", "DMEM 범위 초과 주소 (daddr >= 256)", "P2",
        "256B 범위를 초과한 주소(daddr=256, 0xFFFF_FFFC, 254 SW) 접근 시 기존 영역 무오염 확인",
        "[RTL 메모리 경계 근거] DATA_MEMORY는 daddr[7:0]으로 마스킹하지 않고 32-bit daddr로 직접 인덱싱함. 범위 초과 쓰기가 주소 wrap-around되어 M[0..255]를 오염시키지 않는지 확인하고 SVA_010 경고 동작을 검증해야 함.",
        "M[0..255] 초기화 후 daddr=256 및 daddr=0xFFFF_FFFC에 SW 실행, M[0..3] 무변화 확인",
        "M[0..255] 기존 데이터 100% 보존, SVA_010 Warning 발생 확인",
        "rv32i_neg_test / rv32i_dmem_oob_seq", "UVM Scb + SVA_010", "COV_MEM_BND", "Not Run"
    ),
    (
        "TC_NEG_007", "Boundary/Neg", "Top IMEM 끝 주소 (PC=0x1FC) 실행", "P2",
        "Top-level INSTRUCTION_MEM(128-word) 마지막 엔트리(PC=0x1FC) 실행 및 경계 확인",
        "[Top-Level ROM 경계 근거] INSTRUCTION_MEM.sv:17은 128워드([0:127], PC 0x000~0x1FC) 크기임. 마지막 워드(inst_rom[127])가 정상 실행되고, 역방향 분기 시 정상 복귀함을 확인해야 함.",
        "PC=0x1FC에 유효 명령어 및 역방향 JAL 배치 후 실행",
        "PC=0x1FC 명령어 정상 실행 및 타겟 PC 이동 일치",
        "rv32i_top_smoke_test / rv32i_imem_bnd_seq", "UVM Scb", "COV_PC_01", "Not Run"
    ),

    # 12. Integration Programs & Constrained Random
    (
        "TC_PROG_001", "Integration", "피보나치 수열 계산 프로그램", "P0",
        "반복문(Branch), 덧셈(ADD/ADDI), 메모리 저장/로드(SW/LW)를 결합한 실제 프로그램 실행 검증",
        "[통합 시나리오 근거] 개별 명령어 단위 검증으로는 포착하기 어려운 다수 사이클에 걸친 레지스터 상태 유지, 주소 포인터 증분, 역방향 루프 제어의 종합 정합성을 표준 벤치마크 커널로 검증함.",
        "F(0)=0, F(1)=1부터 F(15)=610까지 계산하여 DMEM[0..63]에 SW로 저장하고 최종 합을 x10에 누적",
        "DMEM[0..63]의 16개 피보나치 수열 및 x10 최종 합이 Golden ISS와 100% 일치",
        "rv32i_prog_test / rv32i_fibonacci_seq", "UVM Scb (ISS)", "COV_PROG", "Not Run"
    ),
    (
        "TC_PROG_002", "Integration", "배열 정렬 (Bubble Sort) 프로그램", "P0",
        "중첩 루프, signed 비교 분기(BLT/BGE), 조건부 배열 원소 swap(LW/SW) 통합 검증",
        "[통합 시나리오 근거] 중첩 분기와 메모리 Read-Modify-Write swap은 부호 비교 오류나 메모리 주소 오계산이 1비트만 발생해도 최종 배열이 완전히 깨지므로 복합 데이터/제어 경로 검증에 매우 효과적임.",
        "음수/양수/INT_MIN/INT_MAX 포함 8개 정수를 DMEM에 저장 후 오름차순 Bubble Sort 어셈블리 시퀀스 실행",
        "정렬 완료 후 DMEM 8개 원소가 오름차순으로 Golden ISS 결과와 100% 일치",
        "rv32i_prog_test / rv32i_bubble_sort_seq", "UVM Scb (ISS)", "COV_PROG", "Not Run"
    ),
    (
        "TC_PROG_003", "Integration", "바이트/하프워드 패킹 & 언패킹", "P1",
        "SB/SH/SW + LB/LBU/LH/LHU + SLL/SRL/OR/AND 결합 비트 필드 조작 검증",
        "[통신/프로토콜 데이터 처리 근거] 패킷 파싱 및 레지스터 패킹 시나리오를 통해 Little-Endian 메모리 접근, 부호/제로 확장, 시프트/비트마스크의 복합 정합성을 한 번에 교차 검증함.",
        "4개 바이트 SB 기록 -> LW 읽기 -> 시프트/마스크로 재조립 -> SH 기록 -> LHU/LB로 역검증",
        "매 사이클 RegFile/DMEM 상태가 Golden ISS와 100% 일치",
        "rv32i_prog_test / rv32i_bitpack_seq", "UVM Scb (ISS)", "COV_PROG", "Not Run"
    ),
    (
        "TC_PROG_004", "Integration", "스택 기반 재귀/중첩 호출 (Sum 1..10)", "P1",
        "스택 포인터(x2) 기반 JAL/JALR 재귀 호출 및 복귀, 프레임 save/restore 검증",
        "[SW ABI 실행 능력 근거] 재귀 호출은 JAL, JALR, 음수/양수 오프셋 SW/LW(스택 push/pop), 조건 분기 탈출이 모두 완벽해야 성공하므로 CPU 핵심 기능의 종합 관문 역할을 함.",
        "x2=252 초기화 후 sum(10) = 10 + sum(9) ... + 1 = 55를 재귀 호출로 계산",
        "최종 반환 레지스터 x10 == 55, 스택 포인터 x2 == 252 원복, 0 Mismatch",
        "rv32i_prog_test / rv32i_recursive_sum_seq", "UVM Scb (ISS)", "COV_PROG", "Not Run"
    ),
    (
        "TC_RAND_001", "Random", "UVM Constrained Random ALU/U-type 스트레스", "P0",
        "R/I/U-type 랜덤 명령어 대량 스트림으로 Directed 테스트가 놓친 조합 버그 탐색",
        "[UVM CRV 핵심 근거] 수동 Directed 테스트는 엔지니어가 상상한 케이스만 검증함. UVM Constrained Random Verification(CRV)으로 10,000+ 사이클에 걸쳐 모든 레지스터/오퍼랜드/경계값 dist 조합을 무작위 탐색해야 예측 불가능한 코너 버그와 Cross Coverage 홀을 제거할 수 있음.",
        "rv32i_rand_alu_seq: 경계값(0,1,-1,INT_MIN,INT_MAX) 가중치 dist 제약 + 전 레지스터 x0~x31 랜덤 10,000 사이클 실행 (다수 Seed)",
        "0 Mismatch (매 사이클 PC, RegFile 전체 Golden ISS 비교 일치), ALU/RegFile Functional Coverage 100%",
        "rv32i_rand_alu_test / rv32i_rand_alu_seq", "UVM Scb + Cov", "COV_RAND", "Not Run"
    ),
    (
        "TC_RAND_002", "Random", "UVM Constrained Random Load/Store 혼합 스트레스", "P0",
        "유효 DMEM 범위(0~252) 내 SB/SH/SW/LB/LH/LW/LBU/LHU + ALU 랜덤 혼합 시퀀스 검증",
        "[UVM 메모리 스트레스 근거] 임의 순서의 연속 Store/Load, 부분 바이트 덮어쓰기, 직후 Read-back 조합을 대량 실행해야 메모리 데이터패스 및 바이트 레인 간섭 버그를 완전히 배제할 수 있음.",
        "rv32i_rand_mem_seq: 사전 초기화된 DMEM에서 주소 constraint(0 <= daddr <= 252) 적용 5,000+ 사이클 실행",
        "0 Mismatch (매 사이클 RegFile + DMEM 전체 256B Golden 비교 일치), Memory Cross Coverage 100%",
        "rv32i_rand_mem_test / rv32i_rand_mem_seq", "UVM Scb + Cov", "COV_RAND", "Not Run"
    ),
    (
        "TC_RAND_003", "Random", "UVM Constrained Random Full-ISA Regression", "P1",
        "Branch/JAL/JALR을 포함한 전체 37개 명령어 랜덤 프로그램 다중 Seed 회귀 검증",
        "[Sign-Off 최종 근거] 제어 흐름(Branch/Jump)과 데이터/메모리 명령어가 무작위로 교차할 때의 상호작용(예: 분기 직전 Load, JALR 직후 Store 등)을 20개 이상의 독립 Seed로 검증하여 최종 Functional/Code Coverage 목표를 달성함.",
        "rv32i_rand_full_seq: 전방 점프/제한된 루프 카운터 제약으로 무한루프 방지, 20+ Seeds 회귀 실행",
        "전 Seed Timeout 없이 정상 종료, 0 Mismatch, 0 SVA Error, Func Cov 100% & Line/Branch Cov >= 95%",
        "rv32i_rand_full_test / rv32i_rand_full_seq", "UVM Scb + Cov + SVA", "COV_RAND", "Not Run"
    ),
]


# ISA Matrix Data (Sheet 4: 04_ISA_Matrix)
ISA_ROWS = [
    (1, "R-type", "ADD", "011_0011", "000", "000_0000", "rd = rs1 + rs2", "-", "PC + 4", "Yes", "None", "Overflow, INT_MAX+1, -1+1", "TC_ALU_R_001, TC_REG_003", "rv32i_alu_r_directed_seq", "In-Scope", "Covered"),
    (2, "R-type", "SUB", "011_0011", "000", "010_0000", "rd = rs1 - rs2", "-", "PC + 4", "Yes", "None", "Underflow, 0-1, INT_MIN-1", "TC_ALU_R_002", "rv32i_alu_r_directed_seq", "In-Scope", "Covered"),
    (3, "R-type", "SLL", "011_0011", "001", "000_0000", "rd = rs1 << rs2[4:0]", "-", "PC + 4", "Yes", "None", "shamt=0, 31, >=32(wrap)", "TC_ALU_R_003", "rv32i_shift_bnd_seq", "In-Scope", "Covered"),
    (4, "R-type", "SLT", "011_0011", "010", "000_0000", "rd = ($signed(rs1) < $signed(rs2)) ? 1 : 0", "-", "PC + 4", "Yes", "None", "-1 vs 1, INT_MIN vs INT_MAX, Equal", "TC_ALU_R_004", "rv32i_alu_r_directed_seq", "In-Scope", "Covered"),
    (5, "R-type", "SLTU", "011_0011", "011", "000_0000", "rd = (rs1 < rs2) ? 1 : 0", "-", "PC + 4", "Yes", "None", "0xFFFF_FFFF vs 1, 0x7FFF_FFFF vs 0x8000_0000", "TC_ALU_R_005", "rv32i_alu_r_directed_seq", "In-Scope", "Covered"),
    (6, "R-type", "XOR", "011_0011", "100", "000_0000", "rd = rs1 ^ rs2", "-", "PC + 4", "Yes", "None", "x^x=0, 0xAAAA^0x5555, x^-1", "TC_ALU_R_006", "rv32i_alu_r_directed_seq", "In-Scope", "Covered"),
    (7, "R-type", "SRL", "011_0011", "101", "000_0000", "rd = rs1 >> rs2[4:0]", "-", "PC + 4", "Yes", "None", "MSB=1 0-fill, shamt=0, 31, 32", "TC_ALU_R_007", "rv32i_shift_bnd_seq", "In-Scope", "Covered"),
    (8, "R-type", "SRA", "011_0011", "101", "010_0000", "rd = $signed(rs1) >>> rs2[4:0]", "-", "PC + 4", "Yes", "None", "MSB=1 1-fill, MSB=0 0-fill, shamt=31", "TC_ALU_R_008", "rv32i_shift_bnd_seq", "In-Scope", "Covered"),
    (9, "R-type", "OR", "011_0011", "110", "000_0000", "rd = rs1 | rs2", "-", "PC + 4", "Yes", "None", "0xAAAA|0x5555, x|0, x|-1", "TC_ALU_R_009", "rv32i_alu_r_directed_seq", "In-Scope", "Covered"),
    (10, "R-type", "AND", "011_0011", "111", "000_0000", "rd = rs1 & rs2", "-", "PC + 4", "Yes", "None", "0xAAAA&0x5555, mask 패턴 (기존 ROM 누락!)", "TC_ALU_R_010", "rv32i_alu_r_directed_seq", "In-Scope", "Gap (Overwritten)"),

    (11, "I-type", "ADDI", "001_0011", "000", "-", "rd = rs1 + sext(imm[11:0])", "I (12b signed)", "PC + 4", "Yes", "None", "imm=-2048,-1,0,2047; bit30=1 오디코딩 확인", "TC_ALU_I_001, TC_REG_001", "rv32i_alu_i_directed_seq", "In-Scope", "Covered"),
    (12, "I-type", "SLTI", "001_0011", "010", "-", "rd = ($signed(rs1) < sext(imm)) ? 1 : 0", "I (12b signed)", "PC + 4", "Yes", "None", "-1<0, INT_MAX<-1, equal", "TC_ALU_I_002", "rv32i_alu_i_directed_seq", "In-Scope", "Covered"),
    (13, "I-type", "SLTIU", "001_0011", "011", "-", "rd = (rs1 < sext(imm)) ? 1 : 0 (unsigned)", "I (12b signed)", "PC + 4", "Yes", "None", "imm=-1 -> 0xFFFF_FFFF 후 unsigned 비교", "TC_ALU_I_003", "rv32i_alu_i_directed_seq", "In-Scope", "Covered"),
    (14, "I-type", "XORI", "001_0011", "100", "-", "rd = rs1 ^ sext(imm[11:0])", "I (12b signed)", "PC + 4", "Yes", "None", "imm=-1 (bitwise NOT)", "TC_ALU_I_004", "rv32i_alu_i_directed_seq", "In-Scope", "Covered"),
    (15, "I-type", "ORI", "001_0011", "110", "-", "rd = rs1 | sext(imm[11:0])", "I (12b signed)", "PC + 4", "Yes", "None", "음수 imm 상위 20bit 1 채움", "TC_ALU_I_005", "rv32i_alu_i_directed_seq", "In-Scope", "Covered"),
    (16, "I-type", "ANDI", "001_0011", "111", "-", "rd = rs1 & sext(imm[11:0])", "I (12b signed)", "PC + 4", "Yes", "None", "양수 imm 상위 클리어 / 음수 imm 상위 유지", "TC_ALU_I_006", "rv32i_alu_i_directed_seq", "In-Scope", "Covered"),
    (17, "I-type", "SLLI", "001_0011", "001", "000_0000", "rd = rs1 << shamt[4:0]", "I (shamt 5b)", "PC + 4", "Yes", "None", "shamt=0, 31", "TC_ALU_I_007", "rv32i_shift_bnd_seq", "In-Scope", "Covered"),
    (18, "I-type", "SRLI", "001_0011", "101", "000_0000", "rd = rs1 >> shamt[4:0]", "I (shamt 5b)", "PC + 4", "Yes", "None", "MSB=1 0-fill, shamt=0, 31", "TC_ALU_I_008", "rv32i_shift_bnd_seq", "In-Scope", "Covered"),
    (19, "I-type", "SRAI", "001_0011", "101", "010_0000", "rd = $signed(rs1) >>> shamt[4:0]", "I (shamt 5b)", "PC + 4", "Yes", "None", "MSB=1/0, shamt=0(imm=0x400), 31", "TC_ALU_I_009", "rv32i_shift_bnd_seq", "In-Scope", "Covered"),

    (20, "IL-type", "LB", "000_0011", "000", "-", "rd = sext(M[rs1+sext(imm)][7:0])", "I (12b signed)", "PC + 4", "Yes", "Read 1B", "0x80/0xFF sign-ext, 0x7F pos, 음수 offset", "TC_MEM_L_002, TC_MEM_L_006", "rv32i_load_seq", "In-Scope", "Covered"),
    (21, "IL-type", "LH", "000_0011", "001", "-", "rd = sext(M[addr+1:addr])", "I (12b signed)", "PC + 4", "Yes", "Read 2B", "0x8000/0xFFFF sign-ext, 0x0080, Little-Endian", "TC_MEM_L_004, TC_MEM_L_006", "rv32i_load_seq", "In-Scope", "Covered"),
    (22, "IL-type", "LW", "000_0011", "010", "-", "rd = M[addr+3:addr]", "I (12b signed)", "PC + 4", "Yes", "Read 4B", "Little-Endian, 경계 주소(0, 252), St->Ld B2B", "TC_MEM_L_001, TC_MEM_L_007", "rv32i_load_seq", "In-Scope", "Covered"),
    (23, "IL-type", "LBU", "000_0011", "100", "-", "rd = zext(M[addr][7:0])", "I (12b signed)", "PC + 4", "Yes", "Read 1B", "0x80/0xFF zero-ext -> 0x0000_00xx", "TC_MEM_L_003", "rv32i_load_seq", "In-Scope", "Covered"),
    (24, "IL-type", "LHU", "000_0011", "101", "-", "rd = zext(M[addr+1:addr])", "I (12b signed)", "PC + 4", "Yes", "Read 2B", "0x8000/0xFFFF zero-ext -> 0x0000_xxxx", "TC_MEM_L_005", "rv32i_load_seq", "In-Scope", "Covered"),

    (25, "S-type", "SB", "010_0011", "000", "-", "M[rs1+sext(imm)] = rs2[7:0]", "S (12b signed)", "PC + 4", "No", "Write 1B", "인접 3바이트 보존, addr=0/255, 음수 offset", "TC_MEM_S_003, TC_MEM_S_004", "rv32i_store_seq", "In-Scope", "Covered"),
    (26, "S-type", "SH", "010_0011", "001", "-", "M[addr+1:addr] = rs2[15:0]", "S (12b signed)", "PC + 4", "No", "Write 2B", "Little-Endian, 인접 2바이트 보존, addr=254", "TC_MEM_S_002, TC_MEM_S_005", "rv32i_store_seq", "In-Scope", "Covered"),
    (27, "S-type", "SW", "010_0011", "010", "-", "M[addr+3:addr] = rs2[31:0]", "S (12b signed)", "PC + 4", "No", "Write 4B", "Little-Endian, addr=0/252, 음수 offset", "TC_MEM_S_001, TC_MEM_S_005", "rv32i_store_seq", "In-Scope", "Covered"),

    (28, "B-type", "BEQ", "110_0011", "000", "-", "if (rs1 == rs2) PC += sext(imm_b)", "B (13b signed)", "PC+4 / PC+imm", "No", "None", "Taken/Not-Taken, 음수 offset(역방향)", "TC_BR_001, TC_BR_007", "rv32i_branch_all_seq", "In-Scope", "Covered"),
    (29, "B-type", "BNE", "110_0011", "001", "-", "if (rs1 != rs2) PC += sext(imm_b)", "B (13b signed)", "PC+4 / PC+imm", "No", "None", "Taken/Not-Taken, 루프 카운터 감소", "TC_BR_002, TC_BR_007", "rv32i_branch_all_seq", "In-Scope", "Covered"),
    (30, "B-type", "BLT", "110_0011", "100", "-", "if ($signed(rs1) < $signed(rs2)) PC += imm_b", "B (13b signed)", "PC+4 / PC+imm", "No", "None", "-1<1(T), 1<-1(N), Equal(N), INT_MIN/MAX", "TC_BR_003", "rv32i_branch_all_seq", "In-Scope", "Covered"),
    (31, "B-type", "BGE", "110_0011", "101", "-", "if ($signed(rs1) >= $signed(rs2)) PC += imm_b", "B (13b signed)", "PC+4 / PC+imm", "No", "None", "1>=-1(T), Equal(T), -1>=1(N)", "TC_BR_004", "rv32i_branch_all_seq", "In-Scope", "Covered"),
    (32, "B-type", "BLTU", "110_0011", "110", "-", "if (rs1 < rs2) PC += sext(imm_b)", "B (13b signed)", "PC+4 / PC+imm", "No", "None", "1<0xFFFF_FFFF(T), Equal(N)", "TC_BR_005", "rv32i_branch_all_seq", "In-Scope", "Covered"),
    (33, "B-type", "BGEU", "110_0011", "111", "-", "if (rs1 >= rs2) PC += sext(imm_b)", "B (13b signed)", "PC+4 / PC+imm", "No", "None", "0xFFFF_FFFF>=1(T), Equal(T)", "TC_BR_006", "rv32i_branch_all_seq", "In-Scope", "Covered"),

    (34, "UL-type", "LUI", "011_0111", "-", "-", "rd = {imm[31:12], 12'b0}", "U (20b upper)", "PC + 4", "Yes", "None", "0x80000, 0xFFFFF, 0x00000, rd=x0", "TC_U_001, TC_U_003", "rv32i_u_type_seq", "In-Scope", "Covered"),
    (35, "LA-type", "AUIPC", "001_0111", "-", "-", "rd = PC + {imm[31:12], 12'b0}", "U (20b upper)", "PC + 4", "Yes", "None", "PC+0, PC+0x1000, PC-0x1000(wrap), PC+0x8000_0000", "TC_U_002", "rv32i_u_type_seq", "In-Scope", "Covered"),

    (36, "JAL-type", "JAL", "110_1111", "-", "-", "rd = PC + 4; PC = PC + sext(imm_j)", "J (21b signed)", "PC + imm_j", "Yes", "None", "Forward/Backward jump, rd=x0, 분산 imm 비트", "TC_JMP_001, TC_JMP_002", "rv32i_jump_seq", "In-Scope", "Covered"),
    (37, "JALR-type", "JALR", "110_0111", "000", "-", "rd = PC + 4; PC = (rs1 + sext(imm_i)) & ~1", "I (12b signed)", "(rs1+imm)&~1", "Yes", "None", "홀수 주소 LSB 클리어, rd==rs1, 음수 offset", "TC_JMP_003~TC_JMP_006", "rv32i_jalr_corner_seq", "In-Scope", "Partial"),

    (38, "MISC-MEM", "FENCE", "000_1111", "000", "-", "Memory ordering fence (미구현 -> NOP)", "I", "PC + 4", "No", "None", "미지원 Opcode NOP 처리 확인", "TC_NEG_001", "rv32i_illegal_op_seq", "Out-of-Scope", "N/A"),
    (39, "SYSTEM", "ECALL", "111_0011", "000", "000_0000", "Environment call trap (미구현 -> NOP)", "I", "PC + 4", "No", "None", "미지원 Opcode NOP 처리 확인", "TC_NEG_001", "rv32i_illegal_op_seq", "Out-of-Scope", "N/A"),
    (40, "SYSTEM", "EBREAK", "111_0011", "000", "000_0000", "Breakpoint trap (미구현 -> NOP)", "I", "PC + 4", "No", "None", "미지원 Opcode NOP 처리 확인", "TC_NEG_001", "rv32i_illegal_op_seq", "Out-of-Scope", "N/A"),
]


# =============================================================================
# Sheet Builders
# =============================================================================
def build_overview_sheet(wb, tc_start_row, tc_end_row):
    ws = wb.active
    ws.title = "01_Overview"
    col_widths = [18, 22, 16, 16, 16, 16, 32]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "RV32I Single-Cycle CPU UVM 검증 명세서 (UVM Verification Specification)",
        "Methodology: SystemVerilog UVM 1.2  |  Target DUT: RV32I_CPU + DATA_MEMORY (RV32I_TOP)  |  Rev 1.1"
    )

    # 1. Document Control
    row = 4
    add_section_header(ws, row, max_col, "1. 문서 정보 및 UVM 검증 개요 (Document Control & Overview)")
    row += 1
    meta_rows = [
        ("문서명", "RV32I CPU UVM 검증 명세서 (Verification Plan & Spec)", "문서 버전", "v1.1 (UVM)", "작성일", str(date.today()), "UVM 아키텍처 & 기준 근거 반영"),
        ("검증 방법론", "SystemVerilog UVM 1.2 (CRV + Directed + SVA + Coverage)", "주 검증 DUT", "RV32I_CPU + DATA_MEMORY", "보조 통합 DUT", "RV32I_TOP", "Core UVM + Top Smoke"),
        ("RTL 소스", "./rtl/rv32i_pkg.sv, RV32I_CPU.sv, DATA_MEMORY.sv, INSTRUCTION_MEM.sv, RV32I_TOP.sv", "지원 ISA", "RV32I Base 37종", "검증 작업 경로", "./verification/", "FENCE/ECALL/EBREAK 제외"),
        ("Sign-Off 기준", "P0/P1 TC 100% Pass, 0 UVM_ERROR/FATAL, 0 SVA Error, Functional Cov 100%, Line/Branch Cov >= 95%", "Golden 모델", "UVM Scb 내장 RV32I ISS", "회귀 정책", "Directed + 20+ Seeds", "05_Test_Plan 기준 근거 추적"),
    ]
    for r_idx, m in enumerate(meta_rows):
        fill = FILL_ZEBRA if r_idx % 2 == 1 else FILL_WHITE
        for idx_lbl, col_lbl in [(0, 1), (2, 3), (4, 5)]:
            c = ws.cell(row, col_lbl, m[idx_lbl])
            c.font = FONT_HEADER
            c.fill = FILL_HEADER
            c.alignment = ALIGN_CENTER
            c.border = BORDER_CELL
        for idx_val, col_val, align, bold in [(1, 2, ALIGN_LEFT, False), (3, 4, ALIGN_CENTER, True), (5, 6, ALIGN_CENTER, True), (6, 7, ALIGN_LEFT, False)]:
            c = ws.cell(row, col_val, m[idx_val])
            c.font = FONT_BODY_BOLD if bold else FONT_BODY
            c.fill = fill
            c.alignment = align
            c.border = BORDER_CELL
        ws.row_dimensions[row].height = estimate_row_height(m, col_widths, min_height=25)
        row += 1

    # 2. DUT Module Hierarchy
    row += 1
    add_section_header(ws, row, max_col, "2. DUT 모듈 계층 및 주요 특성 (RTL Architecture Summary)")
    row += 1
    mod_headers = ["계층 / 모듈명", "RTL 파일", "주요 역할", "파라미터 / 크기", "클럭 / 리셋", "주요 검증 포인트", "UVM 검증 레벨"]
    style_table_header(ws, row, mod_headers)
    row += 1
    modules = [
        ("RV32I_TOP", "RV32I_TOP.sv", "CPU + IMEM + DMEM 통합 최상위 모듈", "-", "clk, rst", "외부 포트 clk/rst만 존재 -> 연결 정합성 Smoke 검증", "Top Smoke"),
        ("RV32I_CPU", "RV32I_CPU.sv", "Single-Cycle RV32I 코어 (Control + Datapath)", "-", "clk, rst", "instr/drdata/pc/daddr/dwdata/dwe 포트 노출 -> 주 UVM DUT", "Core UVM (Main)"),
        ("control_unit", "RV32I_CPU.sv", "Opcode/func3/func7 기반 제어 신호 생성", "WAVE_DBG 매크로", "Combinational", "9개 Opcode 진리표, Illegal Opcode default NOP, rst 게이팅 확인", "Core UVM + SVA"),
        ("data_path", "RV32I_CPU.sv", "PC, RegFile, ImmGen, ALU, 5x1/2x1 MUX 통합", "MEM_WIDTH=32", "clk, rst", "wb_src 5x1 전환, JALR LSB 마스킹, Back-to-Back RAW", "Core UVM + SVA"),
        ("program_counter / pc_register", "RV32I_CPU.sv", "32-bit PC 레지스터 (비동기 Active-High Reset)", "32-bit", "posedge clk, posedge rst", "Async rst=1 -> PC=0, 순차 +4, Mid-Reset 복구", "Core UVM + SVA"),
        ("imm_extends", "RV32I_CPU.sv", "I/S/B/U/J 포맷 Immediate 추출 및 부호 확장", "32-bit 출력", "Combinational", "B/J-type 분산 비트 재배치, I/S-type 음수 부호 확장", "Core UVM"),
        ("register_file", "RV32I_CPU.sv", "32 x 32-bit 범용 레지스터 (2R 1W)", "32 x 32b (기본값 4 주의)", "posedge clk (Reset 없음)", "x0 Hardwired 0, WA==RA 동시 R/W, 전 레지스터 앨리어싱 없음", "Core UVM + SVA"),
        ("alu", "RV32I_CPU.sv", "10종 산술/논리/시프트 연산 + 6종 분기 비교", "32-bit, shamt[4:0]", "Combinational", "Signed/Unsigned 경계, SRA 부호 확장, shamt[4:0] 마스킹", "Core UVM"),
        ("DATA_MEMORY", "DATA_MEMORY.sv", "바이트 주소 지정 데이터 RAM (Little-Endian)", "256 x 8b (256B)", "Sync Write / Comb Read (Reset 없음)", "SB/SH/SW 인접 보존, LB/LH/LBU/LHU 확장, 경계(0, 252~255)", "Core UVM (Bound)"),
        ("INSTRUCTION_MEM", "INSTRUCTION_MEM.sv", "고정 128-word 명령어 ROM (word-aligned)", "128 x 32b (512B)", "Combinational", "Core UVM에서는 Active IMEM Agent로 대체하여 동적 명령어 인가", "Top Smoke"),
    ]
    for idx, mod in enumerate(modules):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(mod, start=1):
            cell = ws.cell(row, c_i, val)
            cell.font = FONT_BODY_BOLD if c_i == 1 else (FONT_MONO if c_i == 2 else FONT_BODY)
            cell.fill = fill
            cell.alignment = ALIGN_CENTER if c_i in (2, 4, 5, 7) else ALIGN_LEFT
            cell.border = BORDER_CELL
        ws.row_dimensions[row].height = estimate_row_height(mod, col_widths, min_height=22)
        row += 1

    # 3. Dynamic Verification Progress Dashboard (Formulas referencing 05_Test_Plan)
    row += 1
    add_section_header(ws, row, max_col, "3. 검증 진행 현황 대시보드 (05_Test_Plan 자동 집계)")
    row += 1
    dash_headers = ["카테고리 (Category)", "전체 TC 수", "Pass", "Fail", "Blocked", "Not Run", "통과율 (Pass Rate)"]
    style_table_header(ws, row, dash_headers)
    row += 1

    categories = [
        "Reset/PC", "RegFile", "R-type", "I-type", "Store", "Load",
        "Branch", "U-type", "Jump", "Datapath/Ctrl", "Boundary/Neg", "Integration", "Random"
    ]
    dash_start = row
    tp_cat_rng = f"'05_Test_Plan'!$B${tc_start_row}:$B${tc_end_row}"
    tp_stat_rng = f"'05_Test_Plan'!$L${tc_start_row}:$L${tc_end_row}"

    for idx, cat in enumerate(categories):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        vals = [
            cat,
            f'=COUNTIF({tp_cat_rng}, A{row})',
            f'=COUNTIFS({tp_cat_rng}, A{row}, {tp_stat_rng}, "Pass")',
            f'=COUNTIFS({tp_cat_rng}, A{row}, {tp_stat_rng}, "Fail")',
            f'=COUNTIFS({tp_cat_rng}, A{row}, {tp_stat_rng}, "Blocked")',
            f'=COUNTIFS({tp_cat_rng}, A{row}, {tp_stat_rng}, "Not Run")',
            f'=IFERROR(C{row}/B{row}, 0)',
        ]
        for c_i, val in enumerate(vals, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_BODY_BOLD if c_i in (1, 2) else FONT_BODY
            cell.alignment = ALIGN_LEFT if c_i == 1 else ALIGN_CENTER
            if c_i == 7:
                cell.number_format = "0.0%"
            elif c_i >= 2:
                cell.number_format = "#,##0"
        ws.row_dimensions[row].height = 20
        row += 1

    dash_end = row - 1
    tot_vals = [
        "합계 (Total)",
        f"=SUM(B{dash_start}:B{dash_end})",
        f"=SUM(C{dash_start}:C{dash_end})",
        f"=SUM(D{dash_start}:D{dash_end})",
        f"=SUM(E{dash_start}:E{dash_end})",
        f"=SUM(F{dash_start}:F{dash_end})",
        f"=IFERROR(C{row}/B{row}, 0)",
    ]
    for c_i, val in enumerate(tot_vals, start=1):
        cell = ws.cell(row, c_i, val)
        cell.fill = FILL_SUBTOTAL
        cell.border = BORDER_TOTAL
        cell.font = FONT_BODY_BOLD
        cell.alignment = ALIGN_LEFT if c_i == 1 else ALIGN_CENTER
        if c_i == 7:
            cell.number_format = "0.0%"
        elif c_i >= 2:
            cell.number_format = "#,##0"
    ws.row_dimensions[row].height = 23
    total_row_num = row

    # 4. Priority Summary Table
    row += 2
    add_section_header(ws, row, max_col, "4. 우선순위별(Priority) 테스트 분포 및 Sign-Off 기준")
    row += 1
    prio_headers = ["우선순위", "전체 TC 수", "Pass", "Fail", "Not Run", "비중 (%)", "우선순위 정의 및 적용 기준"]
    style_table_header(ws, row, prio_headers)
    row += 1

    tp_prio_rng = f"'05_Test_Plan'!$D${tc_start_row}:$D${tc_end_row}"
    prio_info = [
        ("P0", "필수(Must-Pass): 전체 37개 ISA 기본 동작, 경계값, Reset, x0 보호, 핵심 통합/UVM 랜덤 스트레스 (Sign-Off 100% Pass 필수)"),
        ("P1", "중요(High): B/J-type 분산 imm 비트 개별 토글, 중첩 함수 호출, Illegal Opcode 안전성, Mid-Reset 복구, Full-ISA Random"),
        ("P2", "보조(Medium): 미정의 func3, Unaligned/OOB 메모리 접근, 2-byte aligned PC 등 RTL 특이 사양 확인"),
    ]
    for idx, (p, desc) in enumerate(prio_info):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        ws.cell(row, 1, p)
        ws.cell(row, 2, f'=COUNTIF({tp_prio_rng}, A{row})')
        ws.cell(row, 3, f'=COUNTIFS({tp_prio_rng}, A{row}, {tp_stat_rng}, "Pass")')
        ws.cell(row, 4, f'=COUNTIFS({tp_prio_rng}, A{row}, {tp_stat_rng}, "Fail")')
        ws.cell(row, 5, f'=COUNTIFS({tp_prio_rng}, A{row}, {tp_stat_rng}, "Not Run")')
        ws.cell(row, 6, f'=IFERROR(B{row}/$B${total_row_num}, 0)')
        ws.cell(row, 7, desc)
        for c_i in range(1, max_col + 1):
            cell = ws.cell(row, c_i)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_BODY
            cell.alignment = ALIGN_LEFT if c_i == 7 else ALIGN_CENTER
            if c_i == 6:
                cell.number_format = "0.0%"
            elif c_i in (2, 3, 4, 5):
                cell.number_format = "#,##0"
        apply_badge(ws.cell(row, 1), p)
        ws.row_dimensions[row].height = estimate_row_height([p, "", "", "", "", "", desc], col_widths, min_height=24)
        row += 1

    configure_sheet_views(ws, col_widths, freeze_cell="A4")


def build_uvm_arch_sheet(wb):
    ws = wb.create_sheet("02_UVM_Architecture")
    col_widths = [24, 20, 12, 36, 36, 26]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "UVM 검증 환경 아키텍처 명세 (UVM Testbench Architecture)",
        "RV32I_CPU + DATA_MEMORY 대상 SystemVerilog UVM 1.2 환경 구성, 컴포넌트 역할, Transaction & Constraint 설계"
    )

    # 1. DUT Boundary Strategy
    row = 4
    add_section_header(ws, row, max_col, "1. UVM DUT 경계(Boundary) 선정 전략 및 근거")
    row += 1
    b_headers = ["검증 모드", "DUT 인스턴스 구성", "모드 구분", "적용 이유 (설계 근거)", "Stimulus / Observation 경로", "적용 테스트 범위"]
    style_table_header(ws, row, b_headers)
    row += 1
    bnd_rows = [
        (
            "Mode A: Core + DMEM UVM\n(주 검증 환경)",
            "DUT = RV32I_CPU + DATA_MEMORY\n(INSTRUCTION_MEM은 UVM IMEM Agent로 대체)",
            "Active",
            "RV32I_TOP은 clk/rst만 외부 노출되고 INSTRUCTION_MEM이 128-word 고정 ROM이므로 UVM Sequence에서 동적으로 명령어/랜덤 시퀀스를 주입할 수 없음. RV32I_CPU의 instr 포트를 UVM IMEM Agent가 직접 드라이브하고 실제 DATA_MEMORY RTL을 연결하면 Directed/CRV/Program 검증을 모두 100% 자동화 가능.",
            "• Drive: rst (Rst Agent), instr (IMEM Driver - 가상 IMEM 또는 스트림 응답)\n• Monitor: pc, instr, daddr, dwdata, drdata, dwe, mem_control + RegFile write-back(bind/probe)",
            "TC_RST, TC_REG, TC_ALU, TC_MEM, TC_BR, TC_U, TC_JMP, TC_DP, TC_NEG, TC_PROG, TC_RAND 전체"
        ),
        (
            "Mode B: Top-Level Smoke\n(연결성 통합 검증)",
            "DUT = RV32I_TOP\n(RV32I_CPU + INSTRUCTION_MEM + DATA_MEMORY)",
            "Passive",
            "Mode A에서 대체된 INSTRUCTION_MEM과의 최상위 포트 연결(.instr_addr(pc), .*) 및 128-word ROM 경계(PC=0x1FC) 동작에 누락/오연결이 없음을 최종 확인하기 위함.",
            "• Drive: clk, rst (Rst Agent)\n• Monitor: 계층 프로브(bind interface)로 pc, instr, DMEM 신호 관측 -> 동일 Scoreboard 재사용",
            "TC_NEG_007 및 Top 연결성 Smoke Regression"
        ),
    ]
    for idx, br in enumerate(bnd_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(br, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_BODY_BOLD if c_i == 1 else FONT_BODY
            cell.alignment = ALIGN_CENTER if c_i == 3 else ALIGN_LEFT
        apply_badge(ws.cell(row, 3), br[2])
        ws.row_dimensions[row].height = estimate_row_height(br, col_widths, min_height=48)
        row += 1

    # 2. UVM Component Architecture
    row += 1
    add_section_header(ws, row, max_col, "2. UVM 컴포넌트 계층 및 역할 정의 (UVM Class Hierarchy)")
    row += 1
    c_headers = ["UVM 컴포넌트 클래스", "Base Class", "Active/Passive", "주요 역할 및 책임 (Responsibilities)", "TLM / Config 연결", "추천 파일명 (./verification/)"]
    style_table_header(ws, row, c_headers)
    row += 1
    comp_rows = [
        ("rv32i_tb_top", "module", "Active", "DUT(RV32I_CPU + DATA_MEMORY) 및 rv32i_if, rv32i_sva 인스턴스화, 클럭 생성, uvm_config_db로 virtual interface 등록, run_test() 호출", "uvm_config_db#(virtual rv32i_if)::set", "tb/rv32i_tb_top.sv"),
        ("rv32i_if", "interface", "Active", "CPU/DMEM 포트 번들링, clocking block(drv_cb, mon_cb) 정의 및 내부 RegFile/WB 관측용 probe 신호 제공", "DUT 포트 연결 + SVA bind 대상", "tb/rv32i_if.sv"),
        ("rv32i_seq_item", "uvm_sequence_item", "Active", "단일 RV32I 명령어 트랜잭션 캡슐화 (opcode, rd, rs1, rs2, func3, func7, imm, 인코딩된 32-bit instr, 관측된 pc/daddr/dwdata/drdata/dwe)", "Sequencer <-> Driver, Monitor -> Scb/Cov", "env/rv32i_seq_item.sv"),
        ("rv32i_rst_agent", "uvm_agent", "Active", "비동기 Active-High rst 구동(초기 리셋, Mid-Reset, Reset 중 Write 보호 시나리오) 및 리셋 이벤트 모니터링", "ap -> Scoreboard (리셋 시 ref_pc=0 동기화)", "agents/rv32i_rst_agent.sv"),
        ("rv32i_imem_agent", "uvm_agent", "Reactive", "Driver: 스트림 모드(매 사이클 명령어 인가) 또는 가상 메모리 모드(PC 인덱싱 ROM 응답, Branch/Jump/Program용) 지원.\nMonitor: 매 클럭 retired (pc, instr, next_pc) 캡처", "imem_ap -> Scoreboard, Coverage", "agents/rv32i_imem_agent.sv"),
        ("rv32i_dmem_agent", "uvm_agent", "Passive", "실제 DATA_MEMORY RTL의 포트(daddr, dwdata, drdata, dwe, mem_control)를 수동 모니터링하여 메모리 트랜잭션 추출", "dmem_ap -> Scoreboard, Coverage", "agents/rv32i_dmem_agent.sv"),
        ("rv32i_vseqr", "uvm_sequencer", "Active", "Reset Sequencer와 IMEM Sequencer 핸들을 보유하여 복합 시나리오(예: 실행 중 Mid-Reset) 조율", "p_sequencer 핸들 연결", "env/rv32i_vseqr.sv"),
        ("rv32i_scoreboard", "uvm_scoreboard", "Passive", "Golden RV32I ISS 내장(ref_pc, ref_reg[0:31], ref_mem[0:255]). 매 사이클 next_pc, rd write 결과, daddr/dwdata/dwe 및 DMEM 바이트를 DUT와 대조하고 불일치 시 `uvm_error 발행", "uvm_analysis_imp (rst, imem, dmem)", "env/rv32i_scoreboard.sv"),
        ("rv32i_coverage", "uvm_subscriber", "Passive", "06_Coverage_SVA에 정의된 Functional Covergroups(cg_isa_decode, cg_alu_ops, cg_memory, cg_branch, cg_u_jump, cg_regfile, cg_sequence) 샘플링", "imem_ap / dmem_ap 연결", "env/rv32i_coverage.sv"),
        ("rv32i_env", "uvm_env", "Active", "rst_agent, imem_agent, dmem_agent, vseqr, scoreboard, coverage 인스턴스화 및 TLM 포트 연결", "Agent AP -> Scb & Cov", "env/rv32i_env.sv"),
        ("rv32i_base_test & Derived Tests", "uvm_test", "Active", "env 생성, 타임아웃/drain_time 설정, 테스트별 Virtual Sequence 실행 및 objection(raise/drop) 관리", "vseq.start(env.vseqr)", "tests/rv32i_tests.sv"),
    ]
    for idx, cr in enumerate(comp_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(cr, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_MONO if c_i in (1, 2, 6) else FONT_BODY
            if c_i == 1:
                cell.font = Font(name="Consolas", size=9.0, bold=True, color="1E3A8A")
            cell.alignment = ALIGN_CENTER if c_i in (2, 3) else ALIGN_LEFT
        apply_badge(ws.cell(row, 3), cr[2])
        ws.row_dimensions[row].height = estimate_row_height(cr, col_widths, min_height=30)
        row += 1

    # 3. Transaction Fields & Constraint Strategy
    row += 1
    add_section_header(ws, row, max_col, "3. UVM Transaction (rv32i_seq_item) 주요 필드 및 Constrained Random 전략")
    row += 1
    t_headers = ["필드 / Constraint 그룹", "타입 / 선언", "구분", "제약 조건 (Constraint) 설계", "제약 설정 근거 (Rationale)", "적용 Sequence"]
    style_table_header(ws, row, t_headers)
    row += 1
    tr_rows = [
        ("opcode", "rand opcode_type_t", "Active", "정상 모드: 9종 유효 opcode 균등/가중치 dist; Negative 모드: constraint_mode(0) 후 미지원 opcode 생성", "유효 ISA 37종 전체를 고르게 커버하면서 Negative 테스트에서는 제약 해제로 Illegal Opcode 주입 가능", "All Random / Neg Seqs"),
        ("rd, rs1, rs2", "rand logic [4:0]", "Active", "x0(경계) 10%, 활성 레지스터 풀(x1~x31) 90%; 동일 레지스터(rd==rs1 또는 rd==rs2) 최소 15% 가중치 부여", "x0 보호, 전 레지스터 히트, Single-cycle 동시 R/W(RAW/Self-Overwrite) 커버리지를 빠르게 달성하기 위함", "rv32i_rand_alu_seq 등"),
        ("func3, func7", "rand logic [2:0] / [6:0]", "Active", "opcode별 합법적 func3/func7만 허용 (예: R-type ADD/SUB/SRL/SRA만 func7[5] 토글, S_type func3 in {0,1,2}, IL_type func3 in {0,1,2,4,5}, B_type func3 != {2,3})", "정상 CRV에서 불법 명령어 노이즈를 배제하고 유효 37종 명령어에 시뮬레이션 자원을 집중하기 위함", "All Random Seqs"),
        ("imm / shamt", "rand logic signed [20:0]", "Active", "I/S-type: {0, 1, -1, 2047, -2048} 경계값 30%, 나머지 균등 70%; Shift: shamt in {0, 1, 31} 30%, 2..30 70%; U-type: {0x00000, 0x00001, 0x80000, 0xFFFFF} 가중치", "순수 균등 난수로는 -2048/+2047/0x80000 같은 핵심 경계값 히트 확률이 극히 낮으므로 dist 가중치로 경계 커버리지 조기 수렴 유도", "rv32i_rand_alu_seq"),
        ("mem_addr_c (Load/Store)", "constraint", "Active", "Random Load/Store 시 base 레지스터 + sext(imm)가 0 <= eff_addr <= 252 범위 내에 들도록 제약 (단, OOB 테스트 제외)", "DATA_MEMORY가 256B([0:255])이므로 SW 접근 시 252 초과 주소는 배열 범위 이탈(X 반환)을 유발함. 유효 메모리 내 집중 스트레스 필수", "rv32i_rand_mem_seq"),
        ("ctrl_flow_c (Branch/Jump)", "constraint", "Active", "Branch/JAL/JALR 타겟이 가상 IMEM 범위 내 4-byte 정렬 주소로 전방 점프하거나, 루프 카운터가 있는 제한된 후방 점프만 허용", "무작위 역방향 점프 시 무한 루프(Hang)에 빠지거나 빈 ROM 영역(X)으로 이탈하는 것을 원천 방지하기 위함", "rv32i_rand_full_seq"),
    ]
    for idx, tr in enumerate(tr_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(tr, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_MONO if c_i in (1, 2, 6) else FONT_BODY
            if c_i == 1:
                cell.font = Font(name="Consolas", size=9.0, bold=True, color="0F172A")
            cell.alignment = ALIGN_CENTER if c_i == 3 else ALIGN_LEFT
        apply_badge(ws.cell(row, 3), tr[2])
        ws.row_dimensions[row].height = estimate_row_height(tr, col_widths, min_height=34)
        row += 1

    configure_sheet_views(ws, col_widths, freeze_cell="A4")


def build_interface_sheet(wb):
    ws = wb.create_sheet("03_Interface_Spec")
    col_widths = [18, 12, 18, 14, 14, 15, 14, 14, 14, 14, 28]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "인터페이스 및 Control Unit 진리표 명세 (Interface & Control Spec)",
        "RV32I_CPU / rv32i_if 포트 정의 및 Opcode별 제어 신호 기대값 기준표"
    )

    # Table 1: RV32I_CPU Interface
    row = 4
    add_section_header(ws, row, max_col, "1. RV32I_CPU 코어 및 UVM Virtual Interface (rv32i_if) 포트 명세")
    row += 1
    p_headers = ["포트명", "방향(CPU)", "타입 / 폭", "클럭 도메인", "리셋 값", "UVM 연결 Agent", "구동 조건", "타이밍 특성", "유효 범위", "연계 검증", "설명"]
    style_table_header(ws, row, p_headers)
    row += 1
    ports = [
        ("clk", "Input", "logic (1b)", "Clock", "-", "rv32i_tb_top", "주기적 토글", "posedge 트리거", "0 / 1", "TB Clock Gen", "시스템 메인 클럭 (예: 10ns / 100MHz)"),
        ("rst", "Input", "logic (1b)", "Async", "-", "rv32i_rst_agent", "Active-High", "Async posedge", "0 / 1", "TC_RST_001~004", "PC만 리셋 (RegFile/DMEM 리셋 미연결 주의)"),
        ("instr", "Input", "logic [31:0]", "Comb", "-", "rv32i_imem_agent (Drv/Mon)", "PC 변경 시 즉시", "Combinational", "32-bit RV32I", "All TCs", "현재 PC에 해당하는 32-bit 명령어 워드"),
        ("drdata", "Input", "logic [31:0]", "Comb", "-", "DATA_MEMORY -> dmem_mon", "IL_type 실행 시", "Combinational", "32-bit (ext 완료)", "TC_MEM_L_001~007", "DMEM에서 부호/제로 확장 완료된 로드 데이터"),
        ("pc", "Output", "logic [31:0]", "posedge clk", "32'h0000_0000", "rv32i_imem_agent (Mon/Drv)", "매 posedge 갱신", "Registered", "32-bit byte addr", "SVA + Scb", "현재 실행 중인 명령어의 바이트 주소"),
        ("daddr", "Output", "logic [31:0]", "Comb (ALU)", "-", "DATA_MEMORY / dmem_mon", "Load/Store 주소", "Combinational", "0~255 (DMEM 256B)", "Scb + SVA_010", "daddr = alu_result (rs1 + sext(imm))"),
        ("dwdata", "Output", "logic [31:0]", "Comb (RF)", "-", "DATA_MEMORY / dmem_mon", "S_type 실행 시", "Combinational", "32-bit rs2 값", "TC_MEM_S_001~006", "dwdata = RD2 (Store 대상 데이터)"),
        ("mem_control", "Output", "s_il_type_func3_t (6b)", "Comb (Ctrl)", "-", "DATA_MEMORY / dmem_mon", "상시 구동", "Combinational", "{opcode[6:4], func3}", "TC_DP_001", "SB/SH/SW(010_xxx), LB/LH/LW/LBU/LHU(000_xxx)"),
        ("dwe", "Output", "logic (1b)", "Comb (Ctrl)", "0 (S_type 외)", "DATA_MEMORY / dmem_mon", "opcode==S_type", "Combinational", "0 / 1", "SVA_003 + Scb", "Data Memory Write Enable (S_type만 1)"),
    ]
    for idx, p in enumerate(ports):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(p, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_MONO if c_i in (1, 3) else FONT_BODY
            if c_i == 1:
                cell.font = Font(name="Consolas", size=9.2, bold=True, color="0F172A")
            cell.alignment = ALIGN_CENTER if c_i in (2, 3, 4, 5, 8) else ALIGN_LEFT
        ws.row_dimensions[row].height = estimate_row_height(p, col_widths, min_height=23)
        row += 1

    # Table 2: Control Unit Truth Table
    row += 1
    add_section_header(ws, row, max_col, "2. Control Unit 제어 신호 진리표 (control_unit 검증 기준)")
    row += 1
    c_headers = [
        "Opcode Type", "opcode[6:0]", "write_en", "alu_src", "wb_src[2:0]",
        "dwe", "branch", "jal_src", "jalr_src", "alu_control[3:0]", "비고 (WB 소스 / PC 동작)"
    ]
    style_table_header(ws, row, c_headers)
    row += 1
    ctrl_rows = [
        ("R_type", "7'b011_0011", "1", "0 (RD2)", "3'd0 (ALU)", "0", "0", "0", "0", "{func7[5], func3}", "rd = alu_result, PC = PC+4"),
        ("I_type", "7'b001_0011", "1", "1 (Imm)", "3'd0 (ALU)", "0", "0", "0", "0", "(f3==101)?{f7[5],f3}:{0,f3}", "rd = alu_result, PC = PC+4"),
        ("IL_type (Load)", "7'b000_0011", "1", "1 (Imm)", "3'd1 (DMEM)", "0", "0", "0", "0", "ALU_ADD (4'b0000)", "daddr = rs1+imm, rd = drdata"),
        ("S_type (Store)", "7'b010_0011", "0", "1 (Imm)", "3'd0 (X)", "1", "0", "0", "0", "ALU_ADD (4'b0000)", "daddr = rs1+imm, M[daddr] = RD2"),
        ("B_type (Branch)", "7'b110_0011", "0", "0 (RD2)", "3'd0 (X)", "0", "1", "0", "0", "{1'b0, func3}", "PC = b_taken ? PC+imm_b : PC+4"),
        ("UL_type (LUI)", "7'b011_0111", "1", "0 (X)", "3'd2 (Imm)", "0", "0", "0", "0", "ALU_ADD (4'b0000)", "rd = imm_extend ({imm20,12'b0})"),
        ("LA_type (AUIPC)", "7'b001_0111", "1", "0 (X)", "3'd3 (PC+Imm)", "0", "0", "0", "0", "ALU_ADD (4'b0000)", "rd = PC + imm_extend (PC_ALU_1)"),
        ("JAL_type", "7'b110_1111", "1", "0 (X)", "3'd4 (PC+4)", "0", "0", "1", "0", "ALU_ADD (4'b0000)", "rd = PC+4, PC = PC + imm_j"),
        ("JALR_type", "7'b110_0111", "1", "1 (Imm)", "3'd4 (PC+4)", "0", "0", "1", "1", "ALU_ADD (4'b0000)", "rd = PC+4, PC = (rs1+imm_i)&~1"),
        ("Default (Illegal)", "Others", "0", "0", "3'd0", "0", "0", "0", "0", "ALU_ADD (4'b0000)", "NOP 동작 (Reg/Mem 무변화, PC+4)"),
    ]
    for idx, cr in enumerate(ctrl_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(cr, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_BODY_BOLD if c_i == 1 else (FONT_MONO if c_i in (2, 10) else FONT_BODY)
            cell.alignment = ALIGN_LEFT if c_i in (1, 11) else ALIGN_CENTER
        ws.row_dimensions[row].height = estimate_row_height(cr, col_widths, min_height=22)
        row += 1

    # Table 3: Datapath MUX Reference
    row += 1
    add_section_header(ws, row, max_col, "3. 주요 데이터패스 MUX 선택 기준 (data_path)")
    row += 1
    m_headers = ["MUX 인스턴스", "Select 신호", "Sel = 0", "Sel = 1", "Sel = 2", "Sel = 3", "Sel = 4", "Default", "출력 신호", "관련 명령어", "검증 포인트"]
    style_table_header(ws, row, m_headers)
    row += 1
    mux_rows = [
        ("EXTEND_MUX (2x1)", "alu_src", "RD2", "imm_extend", "-", "-", "-", "-", "alusrc_mux", "R/B(0), I/IL/S/JALR(1)", "ALU 두 번째 피연산자 선택"),
        ("DATA_MEM_MUX (5x1)", "wb_src[2:0]", "alu_result", "drdata", "imm_extend", "pc_mux_1 (PC+Imm)", "pc_mux_0 (PC+4)", "32'd0", "WD", "R/I(0), L(1), LUI(2), AUIPC(3), J(4)", "5~7 미사용 값 입력 시 0 출력"),
        ("JALR_MUX (2x1)", "jalr_src", "pc_mux_1 (PC+Imm)", "{alu_result[31:1], 1'b0}", "-", "-", "-", "-", "jalr_mux", "B/JAL(0), JALR(1)", "JALR LSB 0 강제 마스킹"),
        ("PC_MUX (2x1)", "jal_src | pc_src", "pc_mux_0 (PC+4)", "jalr_mux", "-", "-", "-", "-", "pc_branch", "순차(0), Branch Taken/Jump(1)", "pc_src = b_taken & branch"),
    ]
    for idx, mr in enumerate(mux_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(mr, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_BODY_BOLD if c_i == 1 else (FONT_MONO if c_i in (2, 9) else FONT_BODY)
            cell.alignment = ALIGN_LEFT if c_i in (1, 10, 11) else ALIGN_CENTER
        ws.row_dimensions[row].height = estimate_row_height(mr, col_widths, min_height=24)
        row += 1

    configure_sheet_views(ws, col_widths, freeze_cell="A4")


def build_isa_sheet(wb):
    ws = wb.create_sheet("04_ISA_Matrix")
    col_widths = [5, 10, 9, 11, 7, 10, 28, 14, 13, 7, 9, 30, 20, 22, 12, 15, 11]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "RV32I 명령어 검증 매트릭스 (ISA Verification Matrix)",
        "지원 명령어 37종(In-Scope) 및 미지원 Base 명령어 3종(Out-of-Scope) 전수 추적표 (UVM Sequence 연계)"
    )

    header_row = 4
    headers = [
        "No", "Type", "Instr", "opcode[6:0]", "func3", "func7",
        "Operation (Spec)", "Imm Format", "PC Update", "Reg Wr", "Mem",
        "Key Corner Cases", "Linked TC IDs", "UVM Sequence", "Scope", "기존 TB 현황", "검증 상태"
    ]
    style_table_header(ws, header_row, headers)

    start_row = 5
    for idx, r in enumerate(ISA_ROWS):
        row = start_row + idx
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        status_default = "Not Run" if r[14] == "In-Scope" else "N/A"
        full_row = list(r) + [status_default]

        for c_i, val in enumerate(full_row, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            if c_i == 3:
                cell.font = Font(name="Consolas", size=9.2, bold=True, color="0F172A")
            elif c_i in (4, 5, 6, 7, 14):
                cell.font = FONT_MONO
            else:
                cell.font = FONT_BODY
            cell.alignment = ALIGN_LEFT if c_i in (7, 12, 13, 14) else ALIGN_CENTER

        apply_badge(ws.cell(row, 15), full_row[14])
        apply_badge(ws.cell(row, 16), full_row[15])
        apply_badge(ws.cell(row, 17), full_row[16])
        ws.row_dimensions[row].height = estimate_row_height(full_row, col_widths, min_height=22)

    end_row = start_row + len(ISA_ROWS) - 1

    sum_row = end_row + 1
    ws.cell(sum_row, 1, "합계")
    ws.cell(sum_row, 2, f'=COUNTA(C{start_row}:C{end_row})&"종"')
    ws.cell(sum_row, 14, "In-Scope 명령어 / Pass 수:")
    ws.cell(sum_row, 15, f'=COUNTIF(O{start_row}:O{end_row}, "In-Scope")')
    ws.cell(sum_row, 16, f'=COUNTIF(P{start_row}:P{end_row}, "Gap*")&" Gap"')
    ws.cell(sum_row, 17, f'=COUNTIF(Q{start_row}:Q{end_row}, "Pass")&"/"&COUNTIF(O{start_row}:O{end_row}, "In-Scope")')
    for c_i in range(1, max_col + 1):
        cell = ws.cell(sum_row, c_i)
        cell.fill = FILL_SUBTOTAL
        cell.border = BORDER_TOTAL
        cell.font = FONT_BODY_BOLD
        cell.alignment = ALIGN_CENTER if c_i != 14 else ALIGN_RIGHT
    ws.row_dimensions[sum_row].height = 24

    add_status_validation_and_cf(ws, "Q", start_row, start_row + 36)
    ws.auto_filter.ref = f"A{header_row}:Q{end_row}"
    configure_sheet_views(ws, col_widths, freeze_cell="D5")


def build_test_plan_sheet(wb):
    ws = wb.create_sheet("05_Test_Plan")
    col_widths = [13, 13, 22, 8, 28, 42, 34, 32, 26, 16, 13, 11]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "상세 UVM 검증 테스트 계획 및 기준 근거 (Detailed UVM Test Plan & Rationale)",
        f"총 {len(TEST_CASES)}개 UVM 테스트 시나리오 — 각 시나리오별 '기준 근거(ISA Spec / RTL 구조 / 결함 리스크)' 및 UVM Test/Sequence 매핑 명시"
    )

    header_row = 4
    headers = [
        "TC_ID", "Category", "Sub-Feature (세부 기능)", "Priority",
        "Test Objective (검증 목적)", "기준 근거 (Verification Rationale)",
        "Pre-Condition / UVM Stimulus (입력 시나리오)", "Expected Result (기대 결과)",
        "UVM Test / Sequence", "Check Method", "Coverage ID", "Status"
    ]
    style_table_header(ws, header_row, headers)

    start_row = 5
    for idx, tc in enumerate(TEST_CASES):
        row = start_row + idx
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(tc, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            if c_i == 1:
                cell.font = Font(name="Consolas", size=8.8, bold=True, color="1E3A8A")
                cell.alignment = ALIGN_CENTER
            elif c_i in (9, 11):
                cell.font = FONT_MONO
                cell.alignment = ALIGN_LEFT if c_i == 9 else ALIGN_CENTER
            elif c_i in (2, 4, 10, 12):
                cell.font = FONT_BODY
                cell.alignment = ALIGN_CENTER
            elif c_i == 6:
                # Subtle tint to highlight Rationale column readability
                cell.fill = PatternFill("solid", fgColor="F0F7FF" if idx % 2 == 0 else "EBF4FF")
                cell.font = FONT_BODY
                cell.alignment = ALIGN_LEFT
            else:
                cell.font = FONT_BODY
                cell.alignment = ALIGN_LEFT

        apply_badge(ws.cell(row, 4), tc[3])
        apply_badge(ws.cell(row, 12), tc[11])
        ws.row_dimensions[row].height = estimate_row_height(tc, col_widths, min_height=34)

    end_row = start_row + len(TEST_CASES) - 1
    add_status_validation_and_cf(ws, "L", start_row, end_row)
    ws.auto_filter.ref = f"A{header_row}:L{end_row}"
    configure_sheet_views(ws, col_widths, freeze_cell="D5")
    return start_row, end_row


def build_coverage_sva_sheet(wb):
    ws = wb.create_sheet("06_Coverage_SVA")
    col_widths = [14, 18, 22, 38, 12, 10, 32]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "UVM 커버리지 및 Assertion(SVA) 검증 계획 (Coverage & SVA Plan)",
        "rv32i_coverage(uvm_subscriber) Covergroups, Code Coverage 목표 및 rv32i_sva Bind Assertions"
    )

    # Section 1: Functional Coverage
    row = 4
    add_section_header(ws, row, max_col, "1. UVM Functional Coverage Plan (rv32i_coverage uvm_subscriber)")
    row += 1
    cov_headers = ["COV_ID", "Covergroup", "Coverpoint / Cross", "Bins 정의 (Sampling Criteria)", "목표 (%)", "우선순위", "연계 TC / 샘플링 기준"]
    style_table_header(ws, row, cov_headers)
    row += 1

    cov_rows = [
        ("COV_CTRL", "cg_isa_decode", "cp_opcode", "9개 지원 Opcode(R, I, IL, S, B, UL, LA, JAL, JALR) + Illegal bin", "100%", "P0", "TC_DP_001, TC_NEG_001"),
        ("COV_ALU_R", "cg_alu_ops", "cp_r_op x cp_operand_val", "10종 R-type x {0, 1, -1, INT_MIN, INT_MAX, random} Cross", "100%", "P0", "TC_ALU_R_001~010"),
        ("COV_ALU_I", "cg_alu_ops", "cp_i_op x cp_imm12_bnd", "9종 I-type x {0, 1, -1, 2047, -2048, random} Cross", "100%", "P0", "TC_ALU_I_001~009"),
        ("COV_SHIFT", "cg_alu_ops", "cp_shift_op x cp_shamt", "{SLL,SRL,SRA,SLLI,SRLI,SRAI} x {0, 1, 2..30, 31} + rs2[31:5]!=0", "100%", "P0", "TC_ALU_R_003/007/008, I_007~009"),
        ("COV_MEM_S", "cg_memory", "cp_store_op x cp_addr_mod4", "{SB, SH, SW} x {addr[1:0]=0,1,2,3} x {pos_imm, neg_imm}", "100%", "P0", "TC_MEM_S_001~006"),
        ("COV_MEM_L", "cg_memory", "cp_load_op x cp_sign_bit", "{LB,LH,LW,LBU,LHU} x {loaded_MSB=0, loaded_MSB=1}", "100%", "P0", "TC_MEM_L_001~006"),
        ("COV_MEM_BND", "cg_memory", "cp_dmem_boundary", "daddr in {0, 1..3, 124..131, 252, 253..255}", "100%", "P1", "TC_MEM_S_005, L_006, NEG_006"),
        ("COV_MEM_ALIGN", "cg_memory", "cp_unaligned_access", "{SH, SW, LH, LW} x {addr[1:0] != 2'b00}", "100%", "P2", "TC_MEM_S_006"),
        ("COV_BR", "cg_branch", "cp_b_op x cp_b_taken", "6종 Branch x {Taken=1, Not-Taken=0} + {rs1==rs2, rs1!=rs2}", "100%", "P0", "TC_BR_001~006"),
        ("COV_BR_OFF", "cg_branch", "cp_b_offset_dir", "Forward(+offset) / Backward(-offset) 및 imm[12..1] 각 비트 0/1 토글", "100%", "P0", "TC_BR_007, TC_BR_008"),
        ("COV_U", "cg_u_jump", "cp_u_op x cp_imm20_bnd", "{LUI, AUIPC} x {0x00000, 0x00001, 0x80000, 0xFFFFF, others}", "100%", "P0", "TC_U_001~003"),
        ("COV_JMP", "cg_u_jump", "cp_jmp x cp_rd_zero x cp_dir", "{JAL, JALR} x {rd==x0, rd!=x0} x {forward, backward}", "100%", "P0", "TC_JMP_001~003, 006"),
        ("COV_JMP_ODD", "cg_u_jump", "cp_jalr_lsb", "JALR (rs1+imm)[0] == 0 (Even) / == 1 (Odd -> Masked)", "100%", "P0", "TC_JMP_004"),
        ("COV_JMP_SELF", "cg_u_jump", "cp_jalr_self_rw", "JALR에서 rd == rs1 (rd != x0) 발생 케이스", "100%", "P0", "TC_JMP_005"),
        ("COV_REG_01", "cg_regfile", "cp_x0_access", "x0를 RA1, RA2, WA(write_en=1)로 접근하는 모든 경우", "100%", "P0", "TC_REG_001"),
        ("COV_REG_02", "cg_regfile", "cp_all_regs", "RA1[0:31], RA2[0:31], WA[0:31] 전체 32개 레지스터 히트", "100%", "P0", "TC_REG_002"),
        ("COV_REG_03", "cg_regfile", "cp_same_reg_rw", "write_en=1일 때 (WA==RA1), (WA==RA2), (WA==RA1==RA2)", "100%", "P0", "TC_REG_003"),
        ("COV_REG_04", "cg_regfile", "cp_no_wr_wa_nz", "(opcode in {S_type, B_type}) && (instr[11:7] != 0) && !write_en", "100%", "P1", "TC_REG_004"),
        ("COV_HAZARD", "cg_sequence", "cp_back_to_back", "RAW(ALU->ALU, LD->ALU, LD->BR, ST->LD 동일주소) 연속 시퀀스", "100%", "P0", "TC_MEM_L_007, TC_DP_002~003"),
        ("COV_MUX", "cg_datapath", "cp_wb_src_trans", "wb_src 0~4 전 상태 및 상호 전이(Transition) 커버", "100%", "P1", "TC_DP_004"),
        ("COV_RST_01", "cg_reset", "cp_reset_pc", "PC==0 상태 리셋 및 PC!=0 동작 중 Mid-Reset", "100%", "P0", "TC_RST_001, TC_RST_004"),
        ("COV_RST_02", "cg_reset", "cp_rst_write_obs", "rst==1 중 posedge clk에서 write_en / dwe 활성 여부 관측", "100%", "P0", "TC_RST_002"),
        ("COV_PC_01", "cg_pc", "cp_pc_inc_bnd", "순차 PC+4, 역방향 점프, ROM 끝 주소(0x1FC)", "100%", "P0", "TC_RST_003, TC_NEG_007"),
        ("COV_NEG", "cg_negative", "cp_illegal_enc", "미지원 Opcode, 미정의 Load/Store/Branch func3, 2B-aligned PC", "100%", "P2", "TC_NEG_001~005"),
        ("COV_PROG", "cg_integration", "cp_prog_kernels", "Fibonacci, Bubble Sort, Bitpack, Recursive Call 완료 플래그", "100%", "P0", "TC_PROG_001~004"),
        ("COV_RAND", "cg_regression", "cp_rand_seeds", "CRV ALU(>=10k), Mem(>=5k), Full-ISA(>=20 seeds) 누적 달성", "100%", "P0", "TC_RAND_001~003"),
    ]
    for idx, cr in enumerate(cov_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(cr, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_MONO if c_i in (1, 2, 3) else FONT_BODY
            if c_i == 1:
                cell.font = Font(name="Consolas", size=8.8, bold=True, color="1E3A8A")
            cell.alignment = ALIGN_CENTER if c_i in (1, 5, 6) else ALIGN_LEFT
        apply_badge(ws.cell(row, 6), cr[5])
        ws.row_dimensions[row].height = estimate_row_height(cr, col_widths, min_height=23)
        row += 1

    # Section 2: Code Coverage Targets
    row += 1
    add_section_header(ws, row, max_col, "2. Code Coverage 목표 기준 (VCS / Xcelium / Questa 기준)")
    row += 1
    cc_headers = ["Metric", "대상 범위", "목표치", "제외(Waiver) 허용 조건", "측정 시점", "우선순위", "비고"]
    style_table_header(ws, row, cc_headers)
    row += 1
    cc_rows = [
        ("Line / Statement", "RV32I_CPU.sv, DATA_MEMORY.sv", ">= 95%", "WAVE_DBG 디버그 전용 블록 제외 가능", "Regression 완료 시", "P0", "INSTRUCTION_MEM은 TB 성격이므로 제외 권장"),
        ("Branch Coverage", "control_unit, imm_extends, alu, DATA_MEMORY", ">= 95%", "도달 불가 default 분기는 사유 명시 후 Waiver", "Regression 완료 시", "P0", "모든 case 분기 히트 확인"),
        ("Condition Coverage", "alu 비교식, pc_src, JALR/PC MUX 조건", ">= 90%", "상호 배타적 조건 조합 Waiver", "Regression 완료 시", "P1", "I_type func3==101 조건 포함"),
        ("Toggle Coverage", "RV32I_CPU 포트 및 내부 데이터 버스", ">= 90%", "PC 상위 미사용 비트 Waiver", "Random Regression 후", "P1", "32-bit 데이터패스 전 비트 0->1, 1->0 확인"),
    ]
    for idx, cc in enumerate(cc_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(cc, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_BODY_BOLD if c_i in (1, 3) else FONT_BODY
            cell.alignment = ALIGN_CENTER if c_i in (1, 3, 5, 6) else ALIGN_LEFT
        apply_badge(ws.cell(row, 6), cc[5])
        ws.row_dimensions[row].height = estimate_row_height(cc, col_widths, min_height=24)
        row += 1

    # Section 3: SVA Plan
    row += 1
    add_section_header(ws, row, max_col, "3. SystemVerilog Assertions (SVA) 검증 항목 (bind rv32i_sva)")
    row += 1
    sva_headers = ["SVA_ID", "대상 모듈", "검증 항목", "Assertion 조건 (SVA Property)", "Severity", "우선순위", "기준 근거 / 검출 대상 버그"]
    style_table_header(ws, row, sva_headers)
    row += 1
    sva_rows = [
        ("SVA_001", "pc_register", "Async Reset PC=0", "rst |-> (pc == 32'h0000_0000)", "Error", "P0", "비동기 리셋 인가 시 PC 초기화 누락 즉시 검출"),
        ("SVA_002", "register_file", "x0 읽기 항상 0", "(RA1 == 5'd0 |-> RD1 == 32'd0) && (RA2 == 5'd0 |-> RD2 == 32'd0)", "Error", "P0", "RV32I x0 hardwired zero 불변식 위반 검출"),
        ("SVA_003", "control_unit", "dwe 배타성", "dwe |-> (opcode == S_type)", "Error", "P0", "Store 외 명령어에서 DMEM 오기록 원천 차단"),
        ("SVA_004", "control_unit", "write_en 금지 구간", "(opcode == S_type || opcode == B_type) |-> !write_en", "Error", "P0", "S/B-type imm 필드가 WA로 들어가 RegFile 오염되는 현상 차단"),
        ("SVA_005", "control_unit", "branch/jal 제어 배타성", "!(branch && jal_src) && (jalr_src |-> jal_src)", "Error", "P0", "PC_MUX/JALR_MUX 제어 충돌 방지"),
        ("SVA_006", "data_path", "JALR 타겟 LSB=0", "@(posedge clk) disable iff (rst) (jalr_src |=> (pc[0] == 1'b0))", "Error", "P0", "RV32I §2.5 JALR 홀수 주소 LSB 클리어 규칙 상시 감시"),
        ("SVA_007", "data_path", "비분기 PC +4 증가", "@(posedge clk) disable iff (rst) (!(jal_src || (branch && b_taken)) |=> (pc == $past(pc) + 32'd4))", "Error", "P0", "순차 실행 시 PC 오갱신 즉시 검출"),
        ("SVA_008", "RV32I_CPU", "제어 신호 X 전파 금지", "@(posedge clk) disable iff (rst) (!$isunknown({pc, dwe, write_en, branch, jal_src, jalr_src, wb_src}))", "Error", "P0", "리셋 해제 후 제어 경로 X 상태 전파 차단"),
        ("SVA_009", "RV32I_CPU", "Reset 중 Write 경고", "@(posedge clk) (rst |-> (!dwe && !write_en))", "Warning", "P1", "리셋 중 PC=0 명령어에 의한 원치 않는 RegFile/DMEM 쓰기 감시 (RTL_CHK_01)"),
        ("SVA_010", "DATA_MEMORY", "DMEM 주소 범위 감시", "@(posedge clk) disable iff (rst) (dwe |-> (daddr <= 32'd255))", "Warning", "P2", "256B 메모리 범위 초과 쓰기 시 경고 (RTL_CHK_04)"),
    ]
    for idx, sv in enumerate(sva_rows):
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(sv, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            cell.font = FONT_MONO if c_i in (1, 2, 4) else FONT_BODY
            if c_i == 1:
                cell.font = Font(name="Consolas", size=8.8, bold=True, color="1E3A8A")
            cell.alignment = ALIGN_CENTER if c_i in (1, 2, 5, 6) else ALIGN_LEFT
        apply_badge(ws.cell(row, 6), sv[5])
        ws.row_dimensions[row].height = estimate_row_height(sv, col_widths, min_height=26)
        row += 1

    configure_sheet_views(ws, col_widths, freeze_cell="A4")


def build_findings_sheet(wb):
    ws = wb.create_sheet("07_RTL_Review_Findings")
    col_widths = [12, 10, 22, 24, 38, 36, 16]
    max_col = len(col_widths)

    style_title_banner(
        ws, max_col,
        "사전 RTL 분석 및 검증 유의사항 (Pre-Verification RTL Review Findings)",
        "RTL 코드 정적 분석을 통해 도출된 잠재 리스크, 기존 테스트벤치 누락 사항 및 UVM 검증 대응 방안"
    )

    header_row = 4
    headers = [
        "Issue ID", "Severity", "대상 파일 / 위치", "항목 (Title)",
        "상세 분석 내용 (Observation)", "UVM 검증 대응 및 설계 개선 권고안", "연계 TC / SVA"
    ]
    style_table_header(ws, header_row, headers)

    findings = [
        (
            "RTL_CHK_01", "High", "RV32I_CPU.sv\n(register_file, control_unit)\nDATA_MEMORY.sv",
            "Reset 인가 중 RegFile / DMEM 쓰기 차단 미비",
            "rst 신호가 pc_register에만 연결되어 있고 control_unit, register_file, DATA_MEMORY에는 연결되지 않음. 따라서 rst=1 유지 중 posedge clk이 발생하면 PC=0 명령어가 디코딩되어 write_en=1 또는 dwe=1인 경우 레지스터/메모리에 의도치 않은 쓰기가 발생함.",
            "TC_RST_002 및 SVA_009로 현상 확인. 설계 수정 가능 시 write_en/dwe에 !rst 게이팅 추가 권장.",
            "TC_RST_002, SVA_009"
        ),
        (
            "RTL_CHK_02", "High", "INSTRUCTION_MEM.sv\n(L150, L161)",
            "기존 ROM에서 AND 명령어 덮어쓰기 누락",
            "INSTRUCTION_MEM.sv의 initial 블록에서 inst_rom[5]에 AND 명령어(L150)를 할당한 직후 같은 인덱스 inst_rom[5]에 SLL 명령어(L161)를 다시 할당하여 기존 테스트벤치에서 AND 명령어가 단 한 번도 실행되지 않음.",
            "UVM rv32i_alu_r_directed_seq(TC_ALU_R_010)로 AND 명령어 전수 검증 및 ISA 매트릭스 100% 커버.",
            "TC_ALU_R_010"
        ),
        (
            "RTL_CHK_03", "Medium", "RV32I_CPU.sv (L480~519)\nDATA_MEMORY.sv (L20)",
            "Register File 및 Data Memory 리셋 미지원 (초기 X 상태)",
            "register_file과 DATA_MEMORY에 리셋 초기화 로직이 없어 시뮬레이션 시작 시 전체 엔트리가 X 상태임. x0 제외 미초기화 레지스터나 미기록 메모리 읽기 시 X가 데이터패스/PC로 전파될 수 있음.",
            "UVM 초기 시퀀스에서 명시적 SW 초기화(ADDI/LUI) 수행 또는 UVM Scoreboard와 동기화된 백도어 초기화 기준 확립. SVA_008로 X 전파 상시 감시.",
            "TC_REG_001~002, SVA_008"
        ),
        (
            "RTL_CHK_04", "Medium", "DATA_MEMORY.sv\n(L20, L32~87)",
            "DMEM 256B 크기 초과 및 Unaligned 경계 접근",
            "data_mem[0:255]에 32-bit daddr를 직접 인덱싱함. daddr >= 256이거나 daddr=253~255에서 SH/SW/LH/LW 수행 시 배열 범위 이탈(쓰기 무시 또는 X 반환) 발생. 또한 비정렬 예외 없이 바이트 단위 연속 접근으로 동작함.",
            "TC_MEM_S_005~006, TC_NEG_006으로 경계·비정렬 동작 확인. UVM CRV에서는 mem_addr_c (0 <= eff_addr <= 252) 제약 적용.",
            "TC_MEM_S_005, TC_NEG_006, SVA_010"
        ),
        (
            "RTL_CHK_05", "Medium", "INSTRUCTION_MEM.sv\n(L17, L421)",
            "IMEM 128-word 경계 및 하위 2-bit(PC[1:0]) 무시",
            "inst_rom[0:127] (512B, PC=0x000~0x1FC)을 instr_addr[31:2]로 인덱싱함. PC[1:0]=2'b10인 2-byte aligned 점프/분기 시 예외 없이 word-aligned 명령어를 fetch하며, PC >= 0x200 시 X 출력.",
            "Core UVM(Mode A)에서는 Active IMEM Agent(가상 IMEM)로 128-word 제약을 해소하고, Top Smoke(Mode B)에서 TC_NEG_007 검증.",
            "TC_NEG_005, TC_NEG_007"
        ),
        (
            "RTL_CHK_06", "Medium", "RV32I_CPU.sv\n(control_unit L114~215)",
            "미정의 func3 / func7 필드 미검사",
            "1) JALR에서 func3 != 3'b000 미검사, 2) R/I-type에서 func7 bit[5] 외 나머지 6비트 미검사, 3) IL_type 미정의 func3(011,110,111) 시 write_en=1 & drdata=0으로 rd에 0이 기록됨.",
            "Illegal Instruction Trap 미구현 스펙이므로 TC_NEG_001~004로 현재 방어 동작을 확인하고 검증 스펙으로 확정.",
            "TC_NEG_001~004"
        ),
        (
            "RTL_CHK_07", "Low", "RV32I_CPU.sv (L481)",
            "register_file 기본 파라미터 MEM_WIDTH=4",
            "register_file 모듈 기본 파라미터가 MEM_WIDTH=4로 선언되어 있음. data_path에서 .MEM_WIDTH(32)로 오버라이드 중이나 단위 검증 시 누락 위험 존재.",
            "Unit TB 작성 시 반드시 .MEM_WIDTH(32) 지정 확인 (추후 RTL 기본값 32로 정리 권장).",
            "TC_REG_002"
        ),
        (
            "RTL_CHK_08", "Low", "RV32I_CPU.sv (L432)",
            "program_counter 내부 미사용 신호 (pc_d)",
            "program_counter 모듈 내 logic [31:0] pc_d; 선언 후 미사용 (U_PC_REG에 pc_branch 직결). Lint 경고 항목.",
            "기능 영향 없음. Lint 클린업 항목으로 기록.",
            "Lint Check"
        ),
        (
            "RTL_CHK_09", "Info", "RV32I_CPU.sv (L58, L92)",
            "WAVE_DBG 매크로 전역 정의",
            "RV32I_CPU.sv 내부에 `define WAVE_DBG 가 하드코딩되어 합성/시뮬레이션 시 alu_config 디버그 로직이 항상 포함됨.",
            "Code Coverage 측정 시 WAVE_DBG 블록 Waiver 처리 또는 컴파일 옵션(+define+WAVE_DBG) 분리 권장.",
            "Code Coverage Waiver"
        ),
    ]

    start_row = 5
    for idx, f in enumerate(findings):
        row = start_row + idx
        fill = FILL_ZEBRA if idx % 2 == 1 else FILL_WHITE
        for c_i, val in enumerate(f, start=1):
            cell = ws.cell(row, c_i, val)
            cell.fill = fill
            cell.border = BORDER_CELL
            if c_i == 1:
                cell.font = Font(name="Consolas", size=8.8, bold=True, color="1E3A8A")
                cell.alignment = ALIGN_CENTER
            elif c_i == 3:
                cell.font = FONT_MONO
                cell.alignment = ALIGN_LEFT
            elif c_i == 4:
                cell.font = FONT_BODY_BOLD
                cell.alignment = ALIGN_LEFT
            elif c_i in (2, 7):
                cell.font = FONT_BODY
                cell.alignment = ALIGN_CENTER
            else:
                cell.font = FONT_BODY
                cell.alignment = ALIGN_LEFT
        apply_badge(ws.cell(row, 2), f[1])
        ws.row_dimensions[row].height = estimate_row_height(f, col_widths, min_height=34)

    end_row = start_row + len(findings) - 1
    ws.auto_filter.ref = f"A{header_row}:G{end_row}"
    configure_sheet_views(ws, col_widths, freeze_cell="A5")


def main():
    wb = openpyxl.Workbook()

    overview_ws = wb.active  # will become 01_Overview
    build_uvm_arch_sheet(wb)
    build_interface_sheet(wb)
    build_isa_sheet(wb)
    tc_start, tc_end = build_test_plan_sheet(wb)
    build_coverage_sva_sheet(wb)
    build_findings_sheet(wb)

    wb.active = overview_ws
    build_overview_sheet(wb, tc_start, tc_end)

    desired_order = [
        "01_Overview",
        "02_UVM_Architecture",
        "03_Interface_Spec",
        "04_ISA_Matrix",
        "05_Test_Plan",
        "06_Coverage_SVA",
        "07_RTL_Review_Findings",
    ]
    wb._sheets = [wb[name] for name in desired_order]

    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "RV32I_CPU_Verification_Spec.xlsx")
    wb.save(out_path)
    print(f"Successfully generated: {out_path}")
    print(f"Sheets: {wb.sheetnames}")
    print(f"Total Test Cases: {len(TEST_CASES)} (rows {tc_start}..{tc_end})")
    print(f"Total ISA Rows: {len(ISA_ROWS)} (37 In-Scope + 3 Out-of-Scope)")


if __name__ == "__main__":
    main()
