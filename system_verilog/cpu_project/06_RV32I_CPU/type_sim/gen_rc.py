# 타입별 캡처용 nWave signal rc 생성 -> rc/<type>.rc  (같은 신호도 타입마다 진법이 달라 파일을 나눔)
D='/tb_RV32I_TOP/DUT/RV32I_CPU/U_DATA_PATH/'; C='/tb_RV32I_TOP/DUT/RV32I_CPU/U_CONTROL/'; M='/tb_RV32I_TOP/DUT/U_DATA_MEMORY/'
FS='/home/hedu20/Ahnsung/systemverilog/06_type_cap_v4/novas.fsdb'
H='-UNSIGNED -HEX'; S=U=H          # 경계값은 모두 hex 로 표시
cy=lambda c:f'-c {c} -ls solid -lw 1 '
SIG=dict(
 clk=('','/tb_RV32I_TOP/clk'), pc=(H,D+'U_PC_COUNT/pc[31:0]'), op=(cy('ID_BLUE7')+'-UNSIGNED',C+'opcode[6:0]'),
 cfg=(cy('ID_BLUE7')+'-UNSIGNED',C+'alu_config[6:0]'), mc=(cy('ID_GREEN7')+'-UNSIGNED',C+'dbg_mem_control[5:0]'),
 rs1=(cy('ID_YELLOW5')+'-UNSIGNED',D+'dbg_rs1[5:0]'), rs2=(cy('ID_YELLOW5')+'-UNSIGNED',D+'dbg_rs2[5:0]'),
 rd=(cy('ID_YELLOW5')+'-UNSIGNED',D+'dbg_rd[5:0]'),
 imm=(cy('ID_RED7')+S,D+'U_IMM_EXTEND/imm_extend[31:0]'), immh=(cy('ID_RED7')+H,D+'U_IMM_EXTEND/imm_extend[31:0]'),
 a=(cy('ID_RED7')+S,D+'ALU/alu_0[31:0]'), b=(cy('ID_RED7')+S,D+'ALU/alu_1[31:0]'), ah=(cy('ID_RED7')+H,D+'ALU/alu_0[31:0]'),
 y=(cy('ID_RED7')+S,D+'ALU/alu_result[31:0]'), yh=(cy('ID_RED7')+H,D+'ALU/alu_result[31:0]'),
 we=('',C+'write_en'), asrc=('',C+'alu_src'), wb=(H,C+'wb_src[2:0]'), dwe=('',C+'dwe'), br=('',C+'branch'), tk=('',D+'ALU/b_taken'),
 jal=('',C+'jal_src'), jalr=('',C+'jalr_src'), npc=(H,D+'pc_branch[31:0]'), pcimm=(H,D+'pc_mux_1[31:0]'),
 wd=(cy('ID_YELLOW5')+S,D+'REGISTER_FILE/WD[31:0]'), wdh=(cy('ID_YELLOW5')+H,D+'REGISTER_FILE/WD[31:0]'),
 daddr=(U,M+'daddr[31:0]'), dw=(H,M+'dwdata[31:0]'), dr=(H,M+'drdata[31:0]'),
 x15=(S,D+'REGISTER_FILE/register[15][31:0]'), x15h=(H,D+'REGISTER_FILE/register[15][31:0]'), x1h=(H,D+'REGISTER_FILE/register[1][31:0]'),
 **{f'm{k}':(H,M+f'data_mem[{k}][7:0]') for k in (0,1,2,3,252,253,254,255)})
T={ # 타입 : (구간 첫 명령 PC, 다음 타입 첫 명령 PC, 신호)   구간 안에는 그 타입 명령만 있음
 'R':(0x68,0x80,'clk pc cfg asrc a b y we x15'),
 'I':(0x80,0x94,'clk pc cfg asrc a imm y we x15'),
 'S':(0x94,0xa4,'clk pc mc daddr dw dwe m0 m1 m2 m3 m252 m253 m254 m255'),
 'IL':(0xa4,0xc0,'clk pc mc daddr dr wb we x15'),
 'B':(0xc0,0xd0,'clk pc cfg a b br tk imm npc'),
 'JAL':(0xd0,0xf0,'clk pc op imm jal npc we wb wd x1h'),
 'JALR':(0x110,0x118,'clk pc op a y jalr npc wb wd x1h'),
 'LUI':(0x118,0x12c,'clk pc op imm wb wd we x15'),
 'AUIPC':(0x12c,0x140,'clk pc op imm pcimm wb wd we x15')}
PCS=[int(l.split()[0],16) for l in open('sim.log') if l.startswith(' 0000')]      # 실행 순서대로 1줄 = 1 cycle
def span(t):                       # ns : 첫 명령 = 15 ns
    p,q,_=T[t]; return 15+10*PCS.index(p), 15+10*PCS.index(q)
if __name__=='__main__':
    import os; os.makedirs('rc',exist_ok=True)
    for t,(l0,l1,s) in T.items():
        a,b=span(t)
        o=f'''Magic 271485
Revision Verdi_W-2024.09-SP2
viewPort 0 0 1699 898 214 77
openDirFile -d / "" "{FS}"
signalSpacing 5
zoom {a}000.000000 {b}000.000000
cursor {a}000.000000
marker {a}000.000000
top 0
markerPos 30
activeDirFile "" "{FS}"
addGroup "{t} {a}~{b}ns"
'''
        for k in s.split():
            f,p=SIG[k.split(':')[-1]]; o+=f'addSignal {f} -h 15 {p}\n'
        open(f'rc/{t}.rc','w').write(o); print(t,a,b)
