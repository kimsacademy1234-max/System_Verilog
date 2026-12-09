# RV32I CPU 블록도 (ref draw.io 스타일) : python3 draw_block_diagram.py [출력.png]
# 기준 RTL : R / I / S / IL / B / U(LUI, AUIPC) / J(JAL, JALR)
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Polygon

for f in ["/mnt/c/Windows/Fonts/arial.ttf", "/mnt/c/Windows/Fonts/arialbd.ttf"]:
    fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Arial"

OUT = sys.argv[1] if len(sys.argv) > 1 else "RV32I_CPU_block_diagram.png"
W, H = 1540, 1290
fig = plt.figure(figsize=(W / 100, H / 100))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis("off")

K = "#000000"
LW = 1.0
FS = 10.5
RED, BLUE, ORANGE, GRAY, PINK, PURPLE = "#e53935", "#1e3fd8", "#f4901e", "#555555", "#e0407b", "#5b3fd8"


# ------------------------------------------------------------------ helpers
def rect(x0, y0, x1, y1, ec=K, lw=LW, z=2):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="white", ec=ec, lw=lw, zorder=z))


def t(x, y, s, size=FS, ha="center", va="center", color=K, bg=False, z=6, ls=1.15):
    kw = {}
    if bg:
        kw["bbox"] = dict(fc="white", ec="none", pad=0.6)
    ax.text(x, y, s, fontsize=size, ha=ha, va=va, color=color, zorder=z, linespacing=ls, **kw)


def tag(x, y, s, color, size=8.5):
    ax.text(x, y, s, fontsize=size, ha="center", va="center", color=K, zorder=7,
            bbox=dict(fc="white", ec=color, lw=1.2, pad=3.0))


def wire(pts, color=K, lw=LW, arrow=True):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, zorder=3, solid_joinstyle="miter")
    if arrow:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ax.annotate("", xy=(x1, y1), xytext=(x0 + (x1 - x0) * 0.98, y0 + (y1 - y0) * 0.98),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.25",
                                    color=color, lw=0, shrinkA=0, shrinkB=0), zorder=4)


def mux(x0, y0, x1, y1, inset, labels, facing="right", size=11):
    if facing == "right":
        pts = [(x0, y0), (x1, y0 + inset), (x1, y1 - inset), (x0, y1)]
    else:
        pts = [(x0, y0 + inset), (x1, y0), (x1, y1), (x0, y1 - inset)]
    ax.add_patch(Polygon(pts, closed=True, fc="white", ec=K, lw=LW, zorder=2))
    for yy, lab in labels:
        t(x0 + 11 if facing == "right" else x1 - 11, yy, lab, size=size)


def mux_top_y(x0, y0, x1, inset, x, facing="right"):
    """mux 윗변의 x 위치에서의 y (select 선 도착점)"""
    r = (x - x0) / (x1 - x0)
    return y0 + inset * (r if facing == "right" else 1 - r)


def alu_shape(x0, y0, x1, y1, notch):
    h = y1 - y0
    cy = (y0 + y1) / 2
    s = h * 0.2
    pts = [(x0, y0), (x1, y0 + s), (x1, y1 - s), (x0, y1),
           (x0, cy + notch), (x0 + notch * 0.9, cy), (x0, cy - notch)]
    ax.add_patch(Polygon(pts, closed=True, fc="white", ec=K, lw=LW, zorder=2))


def and_gate_left(xr, cy, w=50, h=44):
    """출력이 왼쪽인 AND 게이트 (평평한 쪽 = 오른쪽 입력) / 반환 : 출력 x"""
    r = h / 2
    th = np.linspace(-np.pi / 2, -3 * np.pi / 2, 40)
    arc = [(xr - (w - r) + r * np.cos(a), cy + r * np.sin(a)) for a in th]
    pts = [(xr, cy - r), (xr - (w - r), cy - r)] + arc[1:-1] + [(xr - (w - r), cy + r), (xr, cy + r)]
    ax.add_patch(Polygon(pts, closed=True, fc="white", ec=K, lw=LW, zorder=2))
    return xr - w


def or_gate_left(xr, cy, w=46, h=40):
    """출력이 왼쪽인 OR 게이트 (오목한 쪽 = 오른쪽 입력) / 반환 : 출력 x"""
    r = h / 2
    tip = (xr - w, cy)
    s = np.linspace(0, 1, 30)

    def qbez(p0, p1, p2):
        return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u ** 2 * p2[0],
                 (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u ** 2 * p2[1]) for u in s]
    top = qbez((xr, cy - r), (xr - w * 0.55, cy - r), tip)
    bot = qbez(tip, (xr - w * 0.55, cy + r), (xr, cy + r))
    back = qbez((xr, cy + r), (xr - 10, cy), (xr, cy - r))
    ax.add_patch(Polygon(top + bot[1:] + back[1:], closed=True, fc="white", ec=K, lw=LW, zorder=2))
    return xr - w


# ================================================================ frames
CPU = (225, 25, 1275, 1275)
rect(*CPU, ec="#1f5e4b", lw=1.3, z=0)
t(1262, 45, "RV32I CPU", ha="right", size=11)

CU = (430, 60, 1180, 190)
rect(*CU)
t(640, 82, "Control Unit", size=11)

DP = (250, 210, 1255, 1260)
rect(*DP, z=1)
t(1240, 1243, "Datapath", ha="right", size=11)

# ================================================================ ROM
ROM = (40, 270, 190, 800)
rect(*ROM)
t(115, 215, "ROM\nInstruction\nMemory", size=11)
t(58, 440, "instr", ha="left", size=11)
t(58, 700, "instr_addr", ha="left", size=11)

# ================================================================ RAM
RAM = (1340, 260, 1500, 860)
rect(*RAM)
t(1420, 205, "RAM\nData\nMemory", size=11)
for k, yy in {"dwe": 300, "mem_control": 345, "daddr": 430, "dwdata": 640, "drdata": 730}.items():
    t(1350, yy, k, ha="left", size=11)
ax.add_patch(Polygon([(RAM[0], 830), (RAM[0] + 14, 840), (RAM[0], 850)], closed=True,
                     fc="white", ec=K, lw=LW, zorder=3))

# ================================================================ instruction bus
BUS = 300
wire([(ROM[2], 440), (BUS, 440)], arrow=False)
t(252, 440, "32bit", size=9, bg=True)
ax.plot([BUS, BUS], [95, 580], color=K, lw=LW, zorder=3)
t(BUS, 520, "32bit", size=9, bg=True)
for yy, name, rng in [(95, "funct7", "[31:25]"), (130, "funct3", "[14:12]"), (165, "opcode", "[6:0]")]:
    wire([(BUS, yy), (CU[0], yy)])
    t(345, yy, name, size=9, bg=True)
    t(440, yy, rng, ha="left", size=10.5)

# ================================================================ Control Unit outputs
for k, xx in {"write_en": 600, "alu_src": 815, "alu_control": 955, "wb_src": 1095}.items():
    t(xx, 172, k, size=10.5)
for xx, name, col in [(700, "branch", RED), (880, "jal", BLUE), (1030, "jalr", ORANGE)]:
    tag(xx, 172, name, col, size=10)
    wire([(xx, 184), (xx, 222)], color=col, lw=1.3)
t(1170, 82, "dwe", ha="right", size=10.5)
t(1170, 118, "mem_control", ha="right", size=10.5)

# ================================================================ Register file
RF = (500, 280, 700, 500)
rect(*RF)
t(600, 300, "we", size=11)
t(600, 485, "Register file", size=10.5)
for yy, port, nm, rng in [(330, "RA1", "RS1", "[19:15]"), (375, "RA2", "RS2", "[24:20]"),
                          (420, "WA", "RD", "[11:7]")]:
    wire([(BUS, yy), (RF[0], yy)])
    t(330, yy, "5bit", size=9, bg=True)
    t(395, yy - 14, rng, size=9.5)
    t(450, yy, nm, size=9.5, bg=True)
    t(508, yy, port, ha="left", size=11)
t(508, 458, "WD\n(wdata)", ha="left", size=10.5)
t(692, 330, "RD1", ha="right", size=11)
t(692, 445, "RD2", ha="right", size=11)
wire([(600, 182), (600, RF[1])])

# ================================================================ imm_Extend (I / S / B / U / J)
IMM = (500, 560, 660, 600)
rect(*IMM)
t(580, 580, "imm_Extend", size=11)
wire([(BUS, 580), (IMM[0], 580)])
t(405, 580, "[31:0]", size=9, bg=True)

# ================================================================ ALU src mux
MX1 = (790, 420, 840, 540)
mux(*MX1, 15, [(445, "0"), (510, "1")])
wire([(815, 182), (815, 425)])
wire([(RF[2], 445), (MX1[0], 445)])
t(758, 445, "32bit", size=9, bg=True)
wire([(IMM[2], 580), (750, 580), (750, 510), (MX1[0], 510)])
t(705, 580, "32bit", size=9, bg=True)
t(772, 548, "imm", size=10.5)

# ================================================================ ALU (+ comp)
ALU = (920, 300, 1000, 540)
alu_shape(*ALU, notch=26)
t(938, 330, "a", size=11)
t(938, 495, "b", size=11)
alu_top = ALU[1] + (955 - ALU[0]) / (ALU[2] - ALU[0]) * (ALU[3] - ALU[1]) * 0.2
wire([(955, 182), (955, alu_top)])
t(955, 240, "4bit", size=9, bg=True)
wire([(RF[2], 330), (ALU[0], 330)])
t(860, 330, "32bit", size=9, bg=True)
wire([(MX1[2], 480), (ALU[0], 480)])
t(880, 480, "32bit", size=9, bg=True)

CMP = (944, 452, 984, 476)
rect(*CMP, z=3)
t(964, 464, "comp", size=9)

ALU_Y = 420
wire([(ALU[2], ALU_Y), (1300, ALU_Y), (1300, 430), (RAM[0], 430)])
t(1045, 405, "alu_result", size=10.5)
t(1220, ALU_Y, "32bit", size=9, bg=True)

# ================================================================ dwe / mem_control / dwdata
wire([(CU[2], 82), (1320, 82), (1320, 300), (RAM[0], 300)])
wire([(CU[2], 118), (1295, 118), (1295, 345), (RAM[0], 345)])
t(1295, 250, "6bit", size=9, bg=True)
wire([(720, 445), (720, 640), (RAM[0], 640)])
t(1280, 640, "32bit", size=9, bg=True)

# ================================================================ WB mux (5:1, facing left)
#   0 : alu_result   1 : drdata   2 : imm (LUI)   3 : pc+imm (AUIPC)   4 : pc+4 (JAL/JALR)
MX2 = (1075, 650, 1115, 900)
WB_IN = {0: 680, 1: 730, 2: 780, 3: 830, 4: 870}
mux(*MX2, 22, [(y, str(k)) for k, y in WB_IN.items()], facing="left", size=10.5)
wire([(1095, 182), (1095, mux_top_y(1075, 650, 1115, 22, 1095, "left") + 1)])
t(1095, 240, "3bit", size=9, bg=True)

wire([(1130, ALU_Y), (1130, WB_IN[0]), (MX2[2], WB_IN[0])])          # 0 : alu_result
wire([(RAM[0], WB_IN[1]), (MX2[2], WB_IN[1])])                       # 1 : drdata
t(1300, WB_IN[1], "32bit", size=9, bg=True)
tag(1165, WB_IN[0] - 13, "ALU", RED)
tag(1200, WB_IN[1] - 13, "IL(Load)", GRAY)
tag(1145, WB_IN[2] - 13, "LUI", ORANGE)
tag(1150, WB_IN[3] - 13, "AUIPC", PINK)
tag(1170, WB_IN[4] - 12, "JAL/JALR", PURPLE, size=8)

# WB out -> WD
wire([(MX2[0], 775), (1045, 775), (1045, 705), (460, 705), (460, 458), (RF[0], 458)])
t(560, 705, "32bit", size=9, bg=True)
t(975, 692, "WD", size=10.5)

# ================================================================ PC 영역
PC = (420, 1085, 540, 1145)
rect(*PC)
t(480, 1115, "PC", size=12)

ADD1 = (660, 1020, 720, 1100)     # pc + imm
alu_shape(*ADD1, notch=12)
t(678, 1040, "imm", size=8.5)
t(700, 1060, "+", size=12)
t(678, 1080, "pc", size=8.5)

ADD0 = (660, 1130, 720, 1210)     # pc + 4
alu_shape(*ADD0, notch=12)
t(678, 1150, "pc", size=8.5)
t(700, 1170, "+", size=12)
t(678, 1190, "4", size=8.5)

MX4 = (760, 1030, 795, 1110)      # JALR_MUX : 0 = pc+imm / 1 = alu_result & ~1
mux(*MX4, 12, [(1060, "0"), (1090, "1")], size=10)
MX3 = (840, 1030, 880, 1200)      # PC_MUX : 1 = jalr_mux / 0 = pc+4
mux(*MX3, 15, [(1070, "1"), (1170, "0")])

# pc -> 두 adder
wire([(PC[2], 1115), (600, 1115), (600, 1080), (ADD1[0], 1080)])
wire([(600, 1115), (600, 1150), (ADD0[0], 1150)])
wire([(632, 1190), (ADD0[0], 1190)])
t(622, 1190, "4", size=10.5)

# adder -> mux
wire([(ADD1[2], 1060), (MX4[0], 1060)])
wire([(MX4[2], 1070), (MX3[0], 1070)])
wire([(ADD0[2], 1170), (MX3[0], 1170)])
t(780, 1182, "pc+4", size=9)
# JALR target : alu_result & ~1
wire([(750, 1120), (750, 1090), (MX4[0], 1090)])
t(752, 1126, "alu_result & ~1", size=8.5)
# jalr -> JALR_MUX sel
tag(777, 1000, "jalr", ORANGE, size=9)
wire([(777, 1008), (777, mux_top_y(760, 1030, 795, 12, 777) + 1)], color=ORANGE, lw=1.3)

# PC_MUX -> PC (pc_branch)
wire([(MX3[2], 1115), (910, 1115), (910, 1240), (390, 1240), (390, 1115), (PC[0], 1115)])
t(620, 1240, "pc_branch", size=10.5, bg=True)

# pc -> instr_addr
wire([(560, 1115), (560, 1000), (275, 1000), (275, 700), (ROM[2], 700)])
t(240, 700, "32bit", size=9, bg=True)
t(430, 1000, "pc", size=10.5, bg=True)

# imm -> pc+imm adder / WB 2 (LUI)
wire([(640, IMM[3]), (640, 1040), (ADD1[0], 1040)])
wire([(640, 955), (1235, 955), (1235, WB_IN[2]), (MX2[2], WB_IN[2])])
t(880, 955, "imm", size=10, bg=True)
# pc+imm -> WB 3 (AUIPC)
wire([(740, 1060), (740, 940), (1205, 940), (1205, WB_IN[3]), (MX2[2], WB_IN[3])])
t(880, 928, "pc+imm", size=10)
# pc+4 -> WB 4 (JAL/JALR : rd = pc+4)
wire([(815, 1170), (815, 1220), (1150, 1220), (1150, WB_IN[4]), (MX2[2], WB_IN[4])])
t(1000, 1220, "pc+4", size=10, bg=True)

# ================================================================ branch / jump : PC_MUX sel = jal | (branch & b_taken)
OR_R, OR_Y = 935, 1000
or_out = or_gate_left(OR_R, OR_Y)
tag(972, 990, "jal", BLUE, size=9)
wire([(955, 990), (OR_R - 3, 990)], color=BLUE, lw=1.3)
wire([(or_out, OR_Y), (860, OR_Y), (860, mux_top_y(840, 1030, 880, 15, 860) + 1)])

AND_R, AND_Y = 1005, 1030
and_out = and_gate_left(AND_R, AND_Y)
wire([(and_out, AND_Y), (945, AND_Y), (945, 1010), (OR_R - 3, 1010)])
t(925, 1045, "pc_src", size=9)
tag(1062, 1042, "branch", RED, size=9)
wire([(1036, 1042), (AND_R, 1042)], color=RED, lw=1.3)
wire([(CMP[2], 464), (1025, 464), (1025, 1018), (AND_R, 1018)])
t(1032, 600, "b_taken", size=10.5, ha="left")

fig.savefig(OUT, dpi=170, facecolor="white")
print("saved", OUT)
