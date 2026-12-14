# 타입별 장표 2장씩 (v4 의 raw GIF 슬라이드 2~10 을 교체)  : python3 type_slides.py user4.pptx media out.pptx  (v8.py 가 T·slide_case 를 가져다 씀)
import sys, os, copy
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(HERE + 'build.py', encoding='utf8').read()
i, j = src.index('sldIdLst = prs.slides._sldIdLst'), src.index("BLANK = [")
src = src[:i] + 'sldIdLst = prs.slides._sldIdLst\n' + src[j:]
exec(src[:src.index("exec(open(__file__.replace('build.py', 'engine.py')")])
exec(open(HERE + 'engine.py', encoding='utf8').read())

GX, GY, GW = 0.35, 1.3, 7.0
GH = GW * 1006 / 1200
TX, TW = 7.55, 5.43
SIGS = ['write_en', 'alu_src', 'alu_control', 'wb_src', 'dwe', 'branch', 'jal_src', 'jalr_src']


def table(sl, x, y, widths, rows, rh, ck, size=10, hot=(), mono=(), left=(), dim=()):
    """rows[0] = header.  native table"""
    c, tint, _ = PAL[ck]
    gf = sl.shapes.add_table(len(rows), len(widths), Inches(x), Inches(y), Inches(sum(widths)), Inches(rh * len(rows)))
    tb = gf.table
    tp = tb._tbl.tblPr
    for k in ('firstRow', 'bandRow'):
        tp.set(k, '0')
    sid = tp.find(qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{5940675A-B579-460E-94D1-54222C63F5DA}'      # 스타일 없음, 표 눈금
    for k, w in enumerate(widths):
        tb.columns[k].width = Inches(w)
    for r, row in enumerate(rows):
        tb.rows[r].height = Inches(rh)
        for k, v in enumerate(row):
            ce = tb.cell(r, k)
            ce.margin_left = ce.margin_right = Inches(0.05)
            ce.margin_top = ce.margin_bottom = Inches(0.01)
            ce.vertical_anchor = MSO_ANCHOR.MIDDLE
            ce.fill.solid()
            ce.fill.fore_color.rgb = rgb('1F2937' if r == 0 else tint if r in hot else 'FFFFFF')
            tc = ce._tc.get_or_add_tcPr()
            for q, side in enumerate(('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB')):      # 옅은 회색 테두리
                ln = etree.Element(qn(side), w='9525')
                etree.SubElement(etree.SubElement(ln, qn('a:solidFill')), qn('a:srgbClr')).set('val', 'CBD5E1')
                tc.insert(q, ln)
            p = ce.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if (k in left and r) else PP_ALIGN.CENTER
            rn = p.add_run(); rn.text = v
            f = rn.font; f.size = Pt(size); f.bold = r == 0 or k == 0 or (r in hot and k == 1)
            f.color.rgb = rgb('FFFFFF' if r == 0 else c if (r in hot and k < 2) else '9CA3AF' if r in dim else INK)
            f.name = MONO if (k in mono and r) else KR
            ea = etree.SubElement(rn._r.get_or_add_rPr(), qn('a:ea')); ea.set('typeface', KR)
    return gf


def label(sl, y, t):
    text(sl, TX, y, TW, 0.24, [[(t, dict(size=12, bold=True))]])


def fmt_bar(sl, y, fields, ck):
    """명령어 bit 구조 : (이름, bit 수, 강조)"""
    x, u = TX, TW / 32
    hi = 31
    for n, b, on in fields:
        w = u * b
        box(sl, x, y, w, 0.3, [[(n, dict(size=10 if b > 3 else 9, bold=True, color='FFFFFF' if on else INK))]],
            fill=PAL[ck][0] if on else 'E5E7EB', line='FFFFFF', lw=1, align='c', margin=0)
        text(sl, x, y + 0.3, w, 0.17, [[(f'{hi}:{hi - b + 1}', dict(size=8, color=MUTED))]], align='c')
        x += w
        hi -= b


def slide_path(t):
    sl = prs.slides.add_slide(BLANK)
    header(sl, t['title'], t['concl'])
    chip(sl, '타입별 동작  ·  Data path')
    gifs = []
    for k, g in enumerate(t['gif']):
        gifs.append(sl.shapes.add_picture(HERE + 'in4/' + g, Inches(GX), Inches(GY), width=Inches(GW)))
        gifs[-1].name = f"{t['key']} datapath {k + 1}"
    y = 1.28
    label(sl, y, '명령어 형식')
    fmt_bar(sl, y + 0.27, t['fmt'], t['c'])
    y += 0.83
    ir, cr = t['inst'], [['신호', '값', '근거']] + t['ctrl']
    n1, n2 = len(ir), len(cr)
    rh = min(0.3, (7.15 - y - 0.27 * 2 - 0.14) / (n1 + n2))
    sz = 10 if rh < 0.245 else 11
    label(sl, y, t.get('ilabel', '명령어 설명'))
    y += 0.27
    table(sl, TX, y, t['iw'], ir, rh, t['c'], size=sz, mono=t['imono'], left=(len(t['iw']) - 1,))
    y += rh * n1 + 0.14
    label(sl, y, '제어 신호 truth table')
    y += 0.27
    hot = [k for k, r in enumerate(cr) if k and r[0] in t['hot']]
    table(sl, TX, y, [1.15, 1.25, 3.03], cr, rh, t['c'], size=sz, mono=(0, 1), left=(2,), hot=hot,
          dim=[k for k in range(1, n2) if k not in hot])
    if len(gifs) == 2:                               # B-type : not taken -> (click) taken
        tags = []
        for lab, sub, ck in (('NOT TAKEN', 'PC + 4', 'slate'), ('TAKEN', 'PC + imm', 'red')):
            tags.append(box(sl, GX + 5.88, GY + 5.2, 1.08, 0.46,
                            [[(lab, dict(size=11, bold=True, color='FFFFFF'))],
                             [(sub, dict(size=9, color='FFFFFF', font=MONO))]],
                            fill=PAL[ck][0], align='c', margin=0.01, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2))
        an = Anim()
        an.click(ins=[gifs[1], tags[1]], outs=[gifs[0], tags[0]])
        build_timing(sl, an)
    return sl


CASEC = ['blue', 'red', 'green']


def slide_case(t):
    sl = prs.slides.add_slide(BLANK)
    header(sl, t['title2'], t['concl2'])
    chip(sl, '타입별 동작  ·  C code simulation')
    # ---- C code
    cx, cy, cw, ch = 0.35, 1.3, 4.1, 2.6
    box(sl, cx, cy, cw, ch, '', fill='262B36', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    text(sl, cx + cw - 1.5, cy + 0.05, 1.4, 0.22, [[('type_test.c', dict(size=9, color='8B95A7', font=MONO))]], align='r')
    code, pt = t['code'], 12
    lh = min(0.29, (ch - 0.4) / len(code))
    y0 = cy + 0.28 + (ch - 0.4 - lh * len(code)) / 2
    cwid = 0.5498 * pt / 72
    for k, ln in enumerate(code):
        segs = []
        for w in _re.split(r'(\b\w+\b|//.*)', ln):
            if w:
                segs.append((w, dict(size=pt, font=MONO, color='8B95A7' if w.startswith('//') else 'C678DD' if w in KW | {
                    'do', 'else', 'signed', 'unsigned', 'char', 'short'} else '61AFEF' if w in ('get',) else 'E5E7EB')))
        sp = text(sl, cx + 0.5, y0 + lh * k, cw - 0.55, lh, [segs or [(' ', {})]])
        sp.text_frame.word_wrap = False
    # ---- case table
    X = [4.65, 5.1, 7.35, 10.2]                      # 번호 · asm · 연산 · 결과
    Wd = [0.45, 2.25, 2.85, 2.78]
    for x, w, h in zip(X, Wd, ['', 'asm', '동작', '결과 (simulation)']):
        box(sl, x, cy, w, 0.34, h, fill='1F2937', size=12, bold=True, color='FFFFFF', align='c')
    n = len(t['cases'])
    rh = (ch - 0.34) / n
    an = Anim()
    for k, (lno, (a1, a2), op, res) in enumerate(t['cases']):
        c, tint, lite = PAL[CASEC[k]]
        y = cy + 0.34 + rh * k
        ins = []
        ls = lno if isinstance(lno, tuple) else (lno, lno)
        m = max(len(s) for s in code[ls[0]:ls[1] + 1])
        ins.append(box(sl, cx + 0.45, y0 + lh * ls[0] + 0.01, cwid * m + 0.14, lh * (ls[1] - ls[0] + 1) - 0.02, '',
                       line=lite, lw=2))
        ins.append(box(sl, cx + 0.12, y0 + lh * ls[0] + (lh * (ls[1] - ls[0] + 1) - 0.26) / 2, 0.26, 0.26, str(k + 1),
                       fill=c, shape=MSO_SHAPE.OVAL, size=11, bold=True, color='FFFFFF', align='c', margin=0))
        ins.append(box(sl, X[0], y, Wd[0], rh, CNUM[k], fill=c, line='FFFFFF', size=16, bold=True, color='FFFFFF', align='c'))
        ins.append(box(sl, X[1], y, Wd[1], rh, [[(a1, dict(size=13, bold=True, font=MONO))],
                                                [(a2, dict(size=10, color=MUTED, font=MONO))]], fill=tint, line='FFFFFF', margin=0.1))
        for q, (v, big) in enumerate(((op, 13), (res, 13))):
            ins.append(box(sl, X[2 + q], y, Wd[2 + q], rh,
                           [[(v[0], dict(size=big, bold=True, font=MONO, color=c if q else INK))],
                            [(v[1], dict(size=11, color='374151'))]], fill=tint, line='FFFFFF', margin=0.1))
        an.click(ins=ins)
    # ---- waveform slot
    t0, t1 = t['ns']
    wy = 4.1
    box(sl, 0.35, wy, 12.63, 3.1, [
        [('파형 캡처 자리', dict(size=18, bold=True, color='6B7280'))],
        [(f'{t0} ~ {t1} ns', dict(size=16, bold=True, color=PAL[t['c']][0], font=MONO)),
         (f"   ·   rc/{t['key']}.rc", dict(size=13, color='6B7280'))],
        [(t['sig'], dict(size=11, color='9CA3AF', font=MONO))]],
        fill='F9FAFB', line='9CA3AF', lw=1.5, dash='dash', align='c', name=f"파형자리 {t['key']}")
    build_timing(sl, an)


def ctrl(**kw):
    """RTL control_unit 값 : 지정하지 않은 신호는 0"""
    return [[s, *kw.get(s, ('0', '사용 안 함'))] for s in (SIGS + (['mem_control'] if 'mem_control' in kw else []))]


OP = lambda n: ('opcode', 7, 0)
F = dict(
    R=[('funct7', 7, 1), ('rs2', 5, 1), ('rs1', 5, 1), ('f3', 3, 1), ('rd', 5, 1), ('opcode', 7, 0)],
    I=[('imm[11:0]', 12, 1), ('rs1', 5, 1), ('f3', 3, 1), ('rd', 5, 1), ('opcode', 7, 0)],
    S=[('imm[11:5]', 7, 1), ('rs2', 5, 1), ('rs1', 5, 1), ('f3', 3, 1), ('imm[4:0]', 5, 1), ('opcode', 7, 0)],
    B=[('imm[12|10:5]', 7, 1), ('rs2', 5, 1), ('rs1', 5, 1), ('f3', 3, 1), ('[4:1|11]', 5, 1), ('opcode', 7, 0)],
    J=[('imm[20|10:1|11|19:12]', 20, 1), ('rd', 5, 1), ('opcode', 7, 0)],
    U=[('imm[31:12]', 20, 1), ('rd', 5, 1), ('opcode', 7, 0)])
NOMEM = ('0', '데이터 메모리에 쓰지 않음')
PC4 = ('0', '다음 PC = PC + 4')
XX = ('0 (무관)', 'ALU 결과를 쓰지 않음')
AH = ['명령', 'f7[5]', 'f3', 'alu_control', '동작']

T = [
    dict(key='R', c='red', gif=['s2_7.gif'], fmt=F['R'], title='R – Type  ·  레지스터끼리 연산',
         concl='rs1과 rs2를 ALU로 연산해 rd에 저장하고, 연산 종류는 funct7[5]와 funct3가 정한다',
         iw=[0.8, 0.65, 0.6, 1.15, 2.23], imono=(0, 1, 2, 3, 4),
         inst=[AH, ['ADD', '0', '000', '0_000', 'rd = rs1 + rs2'], ['SUB', '1', '000', '1_000', 'rd = rs1 - rs2'],
               ['SLL', '0', '001', '0_001', 'rd = rs1 << rs2[4:0]'], ['SLT', '0', '010', '0_010', 'rd = rs1 < rs2 (s)'],
               ['SLTU', '0', '011', '0_011', 'rd = rs1 < rs2 (u)'], ['XOR', '0', '100', '0_100', 'rd = rs1 ^ rs2'],
               ['SRL', '0', '101', '0_101', 'rd = rs1 >> rs2[4:0]'], ['SRA', '1', '101', '1_101', 'rd = rs1 >>> rs2[4:0]'],
               ['OR', '0', '110', '0_110', 'rd = rs1 | rs2'], ['AND', '0', '111', '0_111', 'rd = rs1 & rs2']],
         ctrl=ctrl(write_en=('1', '연산 결과를 rd에 저장'), alu_src=('0', 'ALU b = RD2 (rs2)'),
                   alu_control=('{f7[5], f3}', 'f3가 같은 ADD/SUB를 f7[5]로 구분'), wb_src=('0', 'WD = alu_result'), dwe=NOMEM, branch=PC4),
         hot=('write_en', 'alu_src', 'alu_control', 'wb_src'),
         title2='R – Type  ·  C code simulation', concl2='같은 a, b라도 alu_control만 바뀌면 결과가 -14, -18, -4로 달라진다',
         code=['int a = -16, b = 2, r;', '', 'r = a + b;', 'r = a - b;', 'r = a >> b;'],
         cases=[(2, ('add  a5, a3, a4', 'PC 0x48'), ('-16 + 2', 'alu_control = 0_000'), ('a5 = -14', '0xFFFFFFF2')),
                (3, ('sub  a5, a3, a4', 'PC 0x4c'), ('-16 - 2', 'alu_control = 1_000  (f7[5] = 1)'), ('a5 = -18', '0xFFFFFFEE')),
                (4, ('sra  a5, a3, a4', 'PC 0x50'), ('-16 >>> 2', 'alu_control = 1_101  (부호 유지)'), ('a5 = -4', '0xFFFFFFFC'))],
         ns=(165, 215), sig='pc · alu_config · rs1 · rs2 · rd · alu_src · alu_0 · alu_1 · alu_result · write_en · x15(a5)'),
    dict(key='I', c='blue', gif=['s3_9.gif'], fmt=F['I'], title='I – Type  ·  레지스터와 상수 연산',
         concl='R-Type과 같은 ALU 연산을 하되, rs2 대신 부호 확장한 imm을 쓴다 (alu_src = 1)',
         iw=[0.8, 0.65, 0.6, 1.15, 2.23], imono=(0, 1, 2, 3, 4),
         inst=[AH, ['ADDI', '-', '000', '0_000', 'rd = rs1 + imm'], ['SLTI', '-', '010', '0_010', 'rd = rs1 < imm (s)'],
               ['SLTIU', '-', '011', '0_011', 'rd = rs1 < imm (u)'], ['XORI', '-', '100', '0_100', 'rd = rs1 ^ imm'],
               ['ORI', '-', '110', '0_110', 'rd = rs1 | imm'], ['ANDI', '-', '111', '0_111', 'rd = rs1 & imm'],
               ['SLLI', '0', '001', '0_001', 'rd = rs1 << shamt'], ['SRLI', '0', '101', '0_101', 'rd = rs1 >> shamt'],
               ['SRAI', '1', '101', '1_101', 'rd = rs1 >>> shamt']],
         ctrl=ctrl(write_en=('1', '연산 결과를 rd에 저장'), alu_src=('1', 'ALU b = imm_extend'),
                   alu_control=('{0, f3}', 'f3 = 101일 때만 {f7[5], f3}'), wb_src=('0', 'WD = alu_result'), dwe=NOMEM, branch=PC4),
         hot=('write_en', 'alu_src', 'alu_control', 'wb_src'),
         title2='I – Type  ·  C code simulation', concl2='상수가 명령어 안에 들어 있어 rs2를 읽지 않고 한 명령으로 계산한다',
         code=['int a = -16, r;', '', 'r = a + 5;', 'r = a & 15;', 'r = a >> 2;'],
         cases=[(2, ('addi a5, a3, 5', 'PC 0x58'), ('-16 + 5', 'alu_1 = imm = 5'), ('a5 = -11', '0xFFFFFFF5')),
                (3, ('andi a5, a3, 15', 'PC 0x5c'), ('-16 & 15', '하위 4 bit만 남김'), ('a5 = 0', '0x00000000')),
                (4, ('srai a5, a3, 2', 'PC 0x60'), ('-16 >>> 2', 'imm = 0x402 → shamt = 2'), ('a5 = -4', '0xFFFFFFFC'))],
         ns=(205, 255), sig='pc · alu_config · rs1 · rd · alu_src · alu_0 · imm_extend · alu_result · write_en · x15(a5)'),
    dict(key='IL', c='teal', gif=['s4_11.gif'], fmt=F['I'], title='IL – Type  ·  메모리에서 읽기 (Load)',
         concl='ALU는 주소 rs1 + imm을 계산하고, 메모리에서 읽은 drdata를 rd에 저장한다 (wb_src = 1)',
         iw=[0.8, 0.6, 1.15, 2.88], imono=(0, 1, 2),
         inst=[['명령', 'f3', 'mem_control', '동작'], ['LB', '000', '000_000', '1 byte 읽기, 부호 확장'],
               ['LH', '001', '000_001', '2 byte 읽기, 부호 확장'], ['LW', '010', '000_010', '4 byte 읽기'],
               ['LBU', '100', '000_100', '1 byte 읽기, 0 확장'], ['LHU', '101', '000_101', '2 byte 읽기, 0 확장']],
         ctrl=ctrl(write_en=('1', '읽은 값을 rd에 저장'), alu_src=('1', 'ALU b = imm (주소 offset)'),
                   alu_control=('ADD', '주소 = rs1 + imm'), wb_src=('1', 'WD = drdata'), dwe=('0', '읽기만 함'), branch=PC4,
                   mem_control=('{000, f3}', '크기와 부호 확장 방식 선택')),
         hot=('write_en', 'alu_src', 'alu_control', 'wb_src', 'mem_control'),
         title2='IL – Type  ·  C code simulation', concl2='같은 0xFF라도 signed char는 -1, unsigned char는 255로 읽힌다',
         code=['signed char   c  = -1;', 'unsigned char uc = 0xFF;', 'int w = 0x12345678, r;', '', 'r = c;', 'r = uc;', 'r = w;'],
         cases=[(4, ('lb   a5, 15(sp)', 'PC 0x78'), ('M[239] = 0xFF', '부호 확장'), ('a5 = 0xFFFFFFFF', '-1')),
                (5, ('lbu  a5, 14(sp)', 'PC 0x7c'), ('M[238] = 0xFF', '0 확장'), ('a5 = 0x000000FF', '255')),
                (6, ('lw   a5, 8(sp)', 'PC 0x80'), ('M[232~235]', '4 byte 그대로'), ('a5 = 0x12345678', '305419896'))],
         ns=(285, 335), sig='pc · mem_control · imm_extend · alu_src · daddr · drdata · wb_src · write_en · x15(a5)'),
    dict(key='S', c='amber', gif=['s5_13.gif'], fmt=F['S'], title='S – Type  ·  메모리에 쓰기 (Store)',
         concl='주소 rs1 + imm에 rs2 값을 쓰고, rd가 없으므로 레지스터에는 쓰지 않는다 (write_en = 0)',
         iw=[0.8, 0.6, 1.15, 2.88], imono=(0, 1, 2),
         inst=[['명령', 'f3', 'mem_control', '동작'], ['SB', '000', '010_000', 'rs2[7:0] → 1 byte 저장'],
               ['SH', '001', '010_001', 'rs2[15:0] → 2 byte 저장'], ['SW', '010', '010_010', 'rs2[31:0] → 4 byte 저장']],
         ctrl=ctrl(write_en=('0', '저장할 rd가 없음'), alu_src=('1', 'ALU b = imm (주소 offset)'),
                   alu_control=('ADD', '주소 = rs1 + imm'), wb_src=('0 (무관)', 'write_en = 0이라 WD를 안 씀'),
                   dwe=('1', 'dwdata(rs2)를 메모리에 씀'), branch=PC4, mem_control=('{010, f3}', '저장 크기 선택')),
         hot=('write_en', 'alu_src', 'alu_control', 'dwe', 'mem_control'),
         title2='S – Type  ·  C code simulation', concl2='같은 값 0x12345678이라도 변수 크기만큼 하위 byte부터 저장된다 (little-endian)',
         code=['int   v = 0x12345678, w;', 'short h;', 'char  d;', '', 'w = v;', 'h = v;', 'd = v;'],
         cases=[(4, ('sw   a1, 8(sp)', 'PC 0x68'), ('addr = 224 + 8 = 232', '4 byte'), ('78 56 34 12', 'M[232] ~ M[235]')),
                (5, ('sh   a1, 6(sp)', 'PC 0x6c'), ('addr = 224 + 6 = 230', '2 byte'), ('78 56', 'M[230] ~ M[231]')),
                (6, ('sb   a1, 5(sp)', 'PC 0x70'), ('addr = 224 + 5 = 229', '1 byte'), ('78', 'M[229]'))],
         ns=(245, 295), sig='pc · mem_control · imm_extend · daddr · dwdata · dwe · data_mem[229] ~ [235]'),
    dict(key='B', c='red', gif=['s6_5.gif', 's6_15.gif'], fmt=F['B'], title='B – Type  ·  조건 분기',
         concl='ALU가 rs1과 rs2를 비교해 참이면 PC + imm, 거짓이면 PC + 4로 간다',
         iw=[0.8, 0.6, 1.15, 2.88], imono=(0, 1, 2, 3),
         inst=[['명령', 'f3', 'alu_control', 'b_taken = 1 조건'], ['BEQ', '000', '0_000', 'rs1 == rs2'], ['BNE', '001', '0_001', 'rs1 != rs2'],
               ['BLT', '100', '0_100', 'rs1 <  rs2 (signed)'], ['BGE', '101', '0_101', 'rs1 >= rs2 (signed)'],
               ['BLTU', '110', '0_110', 'rs1 <  rs2 (unsigned)'], ['BGEU', '111', '0_111', 'rs1 >= rs2 (unsigned)']],
         ctrl=ctrl(write_en=('0', '저장할 rd가 없음'), alu_src=('0', 'ALU b = RD2 (rs2)와 비교'),
                   alu_control=('{0, f3}', 'f3로 비교 조건 선택'), wb_src=('0 (무관)', 'write_en = 0이라 WD를 안 씀'), dwe=NOMEM,
                   branch=('1', 'pc_src = b_taken & branch')),
         hot=('write_en', 'alu_src', 'alu_control', 'branch'),
         title2='B – Type  ·  C code simulation', concl2='if는 조건이 거짓일 때 건너뛰고(+imm), 반복문은 참일 때 뒤로 돌아간다(-imm)',
         code=['int a = -16, b = 2, i = 0;', '', 'if (a == b) r = 1;', 'if (a <  b) r = 2;', 'do { i++; } while (i < b);'],
         cases=[(2, ('bne  a3, a4, +8', 'PC 0x88'), ('-16 != 2  참', 'taken : 0x88 + 8'), ('PC = 0x90', 'r = 1을 건너뜀')),
                (3, ('bge  a3, a4, +8', 'PC 0x90'), ('-16 >= 2  거짓', 'not taken : 0x90 + 4'), ('PC = 0x94', 'r = 2를 실행')),
                (4, ('blt  a2, a4, -4', 'PC 0x9c'), ('1 < 2  참', 'taken : 0x9c - 4'), ('PC = 0x98', 'i++로 되돌아감'))],
         ns=(325, 415), sig='pc · alu_config · alu_0 · alu_1 · branch · b_taken · imm_extend · pc_branch(다음 PC)'),
    dict(key='JAL', c='purple', gif=['s7_23.gif'], fmt=F['J'], title='J – Type (JAL)  ·  PC 기준 점프',
         concl='조건 없이 PC + imm으로 점프하면서, 돌아올 주소 PC + 4를 rd에 저장한다 (wb_src = 4)',
         iw=[1.35, 1.75, 2.33], imono=(0, 1),
         inst=[['쓰임', 'rd', '동작'], ['jal ra, f', 'x1 = PC + 4', '함수 호출 (돌아올 주소 저장)'], ['j label', 'x0 (버림)', '단순 이동 (else, 반복문)']],
         ctrl=ctrl(write_en=('1', '복귀 주소를 rd에 저장'), alu_src=XX, alu_control=('ADD (무관)', 'ALU 결과를 쓰지 않음'),
                   wb_src=('4', 'WD = PC + 4'), dwe=NOMEM, branch=('0', '비교 없이 항상 점프'),
                   jal_src=('1', '다음 PC = 점프 주소'), jalr_src=('0', '점프 주소 = PC + imm')),
         hot=('write_en', 'wb_src', 'jal_src', 'jalr_src'),
         title2='J – Type (JAL)  ·  C code simulation', concl2='함수 호출은 ra에 복귀 주소를 남기고, 단순 이동은 rd = x0이라 남기지 않는다',
         code=['int get(void) { return 7; }', '', 'if (a < b) r = 1;', 'else       r = 2;', 'r = get();'],
         cases=[((2, 3), ('jal  x0, +8', 'PC 0xac  (j)'), ('0xac + 8', 'r = 1 실행 후 else를 건너뜀'), ('PC = 0xb4', 'rd = x0 → 저장 안 함')),
                (4, ('jal  ra, -172', 'PC 0xb4'), ('0xb4 - 172', 'get() 호출'), ('PC = 0x008', 'ra = 0xb8 (복귀 주소)'))],
         ns=(405, 485), sig='pc · opcode · imm_extend · jal_src · pc_branch · wb_src · WD · write_en · x1(ra)'),
    dict(key='JALR', c='indigo', gif=['s8_6.gif'], fmt=F['I'], title='JL – Type (JALR)  ·  레지스터 기준 점프',
         concl='점프 주소를 레지스터에서 가져온다 : PC = (rs1 + imm) & ~1, 그래서 함수 복귀(ret)에 쓴다',
         iw=[1.35, 1.75, 2.33], imono=(0, 1),
         inst=[['쓰임', 'rd', '동작'], ['ret', 'x0 (버림)', 'PC = ra, 함수 복귀'], ['jalr ra, rs1', 'x1 = PC + 4', '함수 포인터 호출']],
         ctrl=ctrl(write_en=('1', '복귀 주소를 rd에 저장'), alu_src=('1', 'ALU b = imm'), alu_control=('ADD', '점프 주소 = rs1 + imm'),
                   wb_src=('4', 'WD = PC + 4'), dwe=NOMEM, branch=('0', '비교 없이 항상 점프'),
                   jal_src=('1', '다음 PC = 점프 주소'), jalr_src=('1', '점프 주소 = alu_result & ~1')),
         hot=('write_en', 'alu_src', 'alu_control', 'wb_src', 'jal_src', 'jalr_src'),
         title2='JL – Type (JALR)  ·  C code simulation', concl2='부를 때 ra에 저장한 0xc0을 ret이 그대로 PC에 넣어 호출한 곳으로 돌아온다',
         code=['int get(void) {', '  return 7;', '}', '', 'int (*fp)(void) = get;', 'r = fp();'],
         cases=[(5, ('jalr ra, 0(s1)', 'PC 0xbc'), ('s1 + 0 = 0x008', '함수 포인터 호출'), ('PC = 0x008', 'ra = 0xc0 (복귀 주소)')),
                (1, ('jalr x0, 0(ra)', 'PC 0x00c  (ret)'), ('ra + 0 = 0xc0', '함수 복귀'), ('PC = 0xc0', 'rd = x0 → 저장 안 함'))],
         ns=(475, 525), sig='pc · opcode · alu_0(rs1) · imm_extend · jal_src · jalr_src · pc_branch · wb_src · WD · x1(ra)'),
    dict(key='LUI', c='amber', gif=['s9_3.gif'], fmt=F['U'], title='U – Type (LUI)  ·  상위 20 bit 상수',
         concl='imm을 왼쪽으로 12 bit 옮겨 그대로 rd에 저장한다 : ALU도 메모리도 거치지 않는다 (wb_src = 2)',
         iw=[1.6, 3.83], imono=(0,),
         inst=[['동작', '설명'], ['rd = imm << 12', '상위 20 bit를 채우고 하위 12 bit는 0'], ['lui + addi', '하위 12 bit를 더해 32 bit 상수 완성 (li)']],
         ctrl=ctrl(write_en=('1', '상수를 rd에 저장'), alu_src=XX, alu_control=('ADD (무관)', 'ALU 결과를 쓰지 않음'),
                   wb_src=('2', 'WD = imm_extend'), dwe=NOMEM, branch=PC4),
         hot=('write_en', 'wb_src'),
         title2='U – Type (LUI)  ·  C code simulation', concl2='32 bit 상수는 lui + addi 두 명령으로 만들고, 하위 12 bit가 음수면 lui에 1을 더해 보정한다',
         code=['int r;', '', 'r = 0x12345678;', 'r = 0x12345ABC;', 'r = 0x80000000;'],
         cases=[(2, ('lui  a5, 0x12345', 'addi a5, a5, 0x678'), ('0x12345000 + 0x678', '하위 12 bit 양수'), ('a5 = 0x12345678', 'PC 0xc4, 0xc8')),
                (3, ('lui  a5, 0x12346', 'addi a5, a5, -1348'), ('0x12346000 - 1348', '0xABC = -1348 → lui에 +1'), ('a5 = 0x12345ABC', 'PC 0xcc, 0xd0')),
                (4, ('lui  a5, 0x80000', 'addi 필요 없음'), ('0x80000000', '하위 12 bit가 0'), ('a5 = 0x80000000', 'PC 0xd4'))],
         ns=(515, 585), sig='pc · opcode · imm_extend · wb_src · WD · write_en · x15(a5)'),
    dict(key='AUIPC', c='pink', gif=['s10_7.gif'], fmt=F['U'], title='U – Type (AUIPC)  ·  PC 기준 주소',
         concl='현재 PC에 imm << 12를 더해 rd에 저장한다 : PC에서 떨어진 거리로 주소를 만든다 (wb_src = 3)',
         iw=[1.75, 3.68], imono=(0,),
         inst=[['동작', '설명'], ['rd = PC+(imm<<12)', 'PC 기준 상위 20 bit 주소'], ['auipc + addi', '하위 12 bit를 더해 변수·함수 주소 완성']],
         ctrl=ctrl(write_en=('1', '주소를 rd에 저장'), alu_src=XX, alu_control=('ADD (무관)', '덧셈은 PC 쪽 adder가 함'),
                   wb_src=('3', 'WD = PC + imm'), dwe=NOMEM, branch=PC4),
         hot=('write_en', 'wb_src'),
         title2='U – Type (AUIPC)  ·  C code simulation', concl2='PC와의 거리로 계산하므로 변수가 멀리 있어도 auipc + addi로 정확한 주소가 나온다',
         code=['int g;     // 0x00001000', 'int far;   // 0x12345000', 'int *p;', '', 'p = &g;', 'p = &far;'],
         cases=[(4, ('auipc a5, 0x1', 'addi  a5, a5, -220'), ('0xdc + 0x1000 = 0x10dc', '0x10dc - 220'), ('a5 = 0x00001000', 'PC 0xdc, 0xe0')),
                (5, ('auipc a5, 0x12345', 'addi  a5, a5, -228'), ('0xe4 + 0x12345000', '0x123450e4 - 228'), ('a5 = 0x12345000', 'PC 0xe4, 0xe8'))],
         ns=(575, 635), sig='pc · opcode · imm_extend · pc + imm · wb_src · WD · write_en · x15(a5)'),
]


FIRST = 3                # 첫 타입의 C code simulation 슬라이드 번호


def REPORT5():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '누락 자료 리포트  ·  추가 캡처 목록', '남은 것은 타입별 파형 9건 (load·store가 섞이지 않게 다시 시뮬레이션한 구간)')
    chip(sl, '작업용 · 발표 전 삭제')
    rows = [['구간', '슬라이드', 'Verdi rc / 그룹', '시간 (ns)', '보여줄 케이스']]
    what = dict(R='ADD · SUB · SRA', I='ADDI · ANDI · SRAI', IL='LB · LBU · LW', S='SW · SH · SB', B='taken · not taken · 뒤로 분기',
                JAL='j · 함수 호출', JALR='함수 포인터 호출 · ret', LUI='lui + addi · 보정 · lui 단독', AUIPC='가까운 변수 · 먼 변수')
    for k, t in enumerate(T):
        rows.append([t['key'] + ' – Type' if len(t['key']) < 3 else t['key'], str(2 * k + FIRST), f"rc/{t['key']}.rc",
                     f"{t['ns'][0]} ~ {t['ns'][1]}", what[t['key']]])
    table(sl, 0.4, 1.35, [2.2, 1.2, 4.4, 1.6, 3.1], rows, 0.44, 'red', size=12, left=())
    text(sl, 0.4, 6.4, 12.5, 0.7, [
        [('타입별  ', dict(bold=True, color='2563EB')), ('서버 06_type_cap_v2 : novas.fsdb + rc/<타입>.rc  (type_test.c 실행 결과, 구간 앞뒤 1 cycle은 nop)', {})]], size=12, anchor='t')


old = list(sldIdLst)
for t in T:
    slide_path(t)
    slide_case(t)
REPORT5()
new = list(sldIdLst)[len(old):]
for s in old[1:10] + old[-1:]:                       # raw GIF 9장 + 이전 리포트 교체
    prs.part.drop_rel(s.get(qn('r:id')))
    sldIdLst.remove(s)
for k, s in enumerate(new[:-1]):
    sldIdLst.remove(s)
    sldIdLst.insert(1 + k, s)
prs.save(OUT)
print('saved', OUT, len(sldIdLst))
