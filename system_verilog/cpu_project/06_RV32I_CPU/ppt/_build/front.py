# 목차 · 스펙 · 메모리 할당 2장  (v8.py 에서 exec)
RR = MSO_SHAPE.ROUNDED_RECTANGLE
kw = lambda t, c=None, **k: (t, dict(color=c, **k) if c else dict(**k))


def AGENDA():
    sl = prs.slides.add_slide(BLANK)
    text(sl, 0.4, 0.22, 12.5, 0.48, [[('발표 목차', dict(size=24, bold=True))]], anchor='t')
    rows = [('teal', 'RV32I CPU 스펙', '구조 · 레지스터 · 메모리 크기 · 지원 명령 37개', []),
            ('purple', '메모리 할당', '변수가 저장되는 영역과 함수별 stack frame', []),
            ('blue', '명령어 타입별 동작', 'Data path와 제어 신호의 근거 → C code simulation',
             ['R', 'I', 'IL', 'S', 'B', 'JAL', 'JALR', 'LUI', 'AUIPC']),
            ('red', 'func.c 전체 동작', 'C code → asm → Register · Stack → 파형',
             ['main 진입', 'bubble_sort 호출', '안쪽 루프', 'swap 호출 · 복귀', '바깥 루프 · 종료'])]
    links, y = [], 1.2
    for n, (ck, t, sub, chips) in enumerate(rows):
        c, tint, _ = PAL[ck]
        h = 1.62 if chips else 1.08
        card = box(sl, 0.6, y, 12.1, h, '', fill='F8FAFC', line='E2E8F0', shape=RR, radius=0.08 if chips else 0.12)
        box(sl, 0.85, y + 0.22, 0.64, 0.64, str(n + 1), fill=c, color='FFFFFF', size=22, bold=True, align='c', margin=0,
            shape=MSO_SHAPE.OVAL)
        text(sl, 1.8, y + 0.2, 4.0, 0.68, [[(t, dict(size=22, bold=True))]])
        text(sl, 5.9, y + 0.2, 6.6, 0.68, [[(sub, dict(size=15, color='4B5563'))]])
        subs = []
        if chips:
            w = (10.65 - 0.1 * (len(chips) - 1)) / len(chips)
            for k, s in enumerate(chips):
                subs.append(box(sl, 1.8 + k * (w + 0.1), y + 1.0, w, 0.42, s, fill=tint, color=c, size=13, bold=True,
                                align='c', margin=0.02, shape=RR, radius=0.25))
        links.append((card, subs))
        y += h + 0.2
    return links


def SPEC():
    sl = prs.slides.add_slide(BLANK)
    header(sl, 'RV32I CPU 스펙', 'RV32I 기본 명령 40개 중 37개를 한 cycle에 하나씩 실행하는 32 bit CPU다')
    rows = [['항목', '사양'],
            ['ISA', 'RV32I  (37 / 40개 구현)'],
            ['구조', 'Single-cycle  (모든 명령 1 cycle, CPI = 1)'],
            ['데이터 폭', '32 bit, little-endian'],
            ['Register file', '32 bit × 32개, 읽기 2 · 쓰기 1 port, x0 = 0 고정'],
            ['PC', 'reset 시 0x0 (비동기), PC + 4 또는 점프 주소'],
            ['Instruction memory', 'ROM  201 word (804 byte), word 단위 읽기'],
            ['Data memory', 'RAM  256 byte, 1 · 2 · 4 byte 접근'],
            ['메모리 타이밍', '읽기 = 조합 회로,  쓰기 = clk 상승 에지'],
            ['미구현', 'misalign 검사, CSR, interrupt']]
    text(sl, 0.4, 1.3, 6.2, 0.3, [[('하드웨어 사양', dict(size=15, bold=True))]])
    table(sl, 0.4, 1.68, [1.85, 4.5], rows, 0.53, 'slate', size=13, left=(1,), dim=(9,))
    text(sl, 7.0, 1.3, 5.9, 0.3, [[('지원 명령  37개', dict(size=15, bold=True))]])
    G = [('R', 'red', 'ADD SUB SLL SLT SLTU XOR SRL SRA OR AND'), ('I', 'blue', 'ADDI SLTI SLTIU XORI ORI ANDI SLLI SRLI SRAI'),
         ('IL', 'teal', 'LB LH LW LBU LHU'), ('S', 'amber', 'SB SH SW'), ('B', 'red', 'BEQ BNE BLT BGE BLTU BGEU'),
         ('J · JL', 'purple', 'JAL JALR'), ('U', 'pink', 'LUI AUIPC')]
    assert sum(len(g[2].split()) for g in G) == 37
    y = 1.68
    for t, ck, ins in G:
        c, tint, _ = PAL[ck]
        L = ins.split()
        nr = (len(L) + 4) // 5
        h = 0.36 * nr + 0.12
        box(sl, 7.0, y, 0.62, h, [[(t, dict(size=15 if len(t) < 3 else 12, bold=True, color='FFFFFF'))]], fill=c, align='c', margin=0)
        box(sl, 7.62, y, 4.72, h, '', fill=tint)
        for k, s in enumerate(L):
            text(sl, 7.72 + (k % 5) * 0.93, y + 0.06 + 0.36 * (k // 5), 0.9, 0.36,
                 [[(s, dict(size=13, bold=True, font=MONO))]], align='c')
        box(sl, 12.34, y, 0.6, h, [[(str(len(L)), dict(size=14, bold=True, color=c))]], fill=tint, align='c', margin=0)
        y += h + 0.09
    box(sl, 7.0, y, 5.94, 0.44, [[('미구현  ', dict(size=12, bold=True, color=MUTED)),
                                  ('FENCE · ECALL · EBREAK', dict(size=12, color=MUTED, font=MONO))]],
        line='9CA3AF', dash='dash', align='c')


def MEM_MAP():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '메모리 할당  ·  변수가 저장되는 영역', '변수의 종류가 저장 위치를 정하고, func.c는 code(ROM)와 stack(RAM)만 쓴다')
    chip(sl, '메모리 할당')
    # C code (개념 예시)
    code = [('int g = 3;', 'amber'), ('int cnt;', 'green'), ('', None), ('void main(void) {', 'slate'), ('  int a = 5;', 'red'),
            ('  int *p = malloc(4);', 'blue'), ('}', None)]
    box(sl, 0.35, 1.68, 3.65, 3.5, '', fill='262B36', shape=RR, radius=0.03)
    text(sl, 2.6, 1.74, 1.3, 0.22, [[('개념 예시', dict(size=9, color='8B95A7'))]], align='r')
    hl = {}
    for k, (s, ck) in enumerate(code):
        yy = 2.05 + k * 0.42
        if ck:
            ind = (len(s) - len(s.lstrip())) * 0.1145
            n = len(s.strip())
            if 'malloc' in s:                                  # p 자체는 stack, 받은 공간만 heap
                ind, n = s.index('malloc') * 0.1145, 10
            hl[ck] = box(sl, 0.5 + ind, yy, 0.16 + n * 0.1145, 0.36, '', fill=PAL[ck][0], alpha=35,
                         line=PAL[ck][2], lw=1.75, shape=RR, radius=0.12)
        text(sl, 0.58, yy, 3.4, 0.36, [[(s.replace(' ', ' '), dict(size=15, color='F3F4F6', font=MONO))]])
    # 일반적인 메모리 영역
    MX, MW = 4.75, 4.2
    text(sl, MX, 1.3, MW, 0.3, [[('일반적인 C 프로그램', dict(size=15, bold=True))]])
    text(sl, 0.35, 1.3, 3, 0.3, [[('C code', dict(size=15, bold=True))]])
    reg = [('red', 'Stack', '지역 변수, 복귀 주소', '함수 호출 ~ return', 1.1), (None, '', '', '', 0.72),
           ('blue', 'Heap', 'malloc으로 받은 공간', 'malloc ~ free', 0.95), ('green', '.bss', '초기값 없는 전역 변수 (0)', '시작 ~ 종료', 0.8),
           ('amber', '.data', '초기값 있는 전역 변수', '시작 ~ 종료', 0.8), ('slate', '.text', '기계어 명령', '시작 ~ 종료', 0.8)]
    y, R = 1.68, {}
    for ck, n, a, b, h in reg:
        if ck:
            c, tint, lite = PAL[ck]
            R[ck] = [box(sl, MX, y, MW, h, '', fill=tint, line=c, lw=1.5),
                     text(sl, MX + 0.12, y, 0.95, h, [[(n, dict(size=17, bold=True, color=c))]]),
                     text(sl, MX + 1.15, y, MW - 1.25, h, [[(a, dict(size=13, bold=True))], [(b, dict(size=11, color='4B5563'))]])]
        else:
            R['gap'] = box(sl, MX, y, MW, h, '', line='9CA3AF', dash='dash')
            gy = y
        y += h
    R['red'].append(arrow(sl, MX + 1.6, gy + 0.04, MX + 1.6, gy + 0.46, 'DC2626', w=3))
    R['red'].append(text(sl, MX + 0.15, gy + 0.08, 1.35, 0.3, [[('아래로 자람', dict(size=11, bold=True, color='DC2626'))]], align='r'))
    R['blue'].append(arrow(sl, MX + 2.5, gy + 0.68, MX + 2.5, gy + 0.26, '2563EB', w=3))
    R['blue'].append(text(sl, MX + 2.65, gy + 0.36, 1.4, 0.3, [[('위로 자람', dict(size=11, bold=True, color='2563EB'))]]))
    text(sl, MX - 0.62, 1.66, 0.56, 0.3, [[('높은', dict(size=10, color=MUTED))], [('주소', dict(size=10, color=MUTED))]], align='r', anchor='t')
    text(sl, MX - 0.62, y - 0.36, 0.56, 0.36, [[('낮은', dict(size=10, color=MUTED))], [('주소', dict(size=10, color=MUTED))]], align='r', anchor='b')
    # 이 CPU
    QX, QW = 9.45, 2.4
    last = [text(sl, QX, 1.3, 3.3, 0.3, [[('이 CPU  ', dict(size=15, bold=True)), ('func.c', dict(size=12, color=MUTED, font=MONO))]])]
    top, H = 1.96, 2.95
    last.append(text(sl, QX, 1.66, QW, 0.28, [[('Data memory (RAM) 256 byte', dict(size=11, bold=True))]], align='c'))
    u = H * 144 / 256
    last += [box(sl, QX, top, QW, u, [[('Stack', dict(size=17, bold=True, color='DC2626'))], [('최대 144 byte', dict(size=12))]],
                 fill='FEE2E2', line='DC2626', lw=1.5, align='c'),
             box(sl, QX, top + u, QW, H - u, [[('안 쓰는 공간 112 byte', dict(size=12, color=MUTED))]], line='9CA3AF', dash='dash', align='c')]
    for a, t in ((0, '256 ← sp 시작'), (u, '112'), (H, '0')):
        last.append(text(sl, QX + QW + 0.08, top + a - 0.13, 1.35, 0.26, [[(t, dict(size=10, bold=a == 0, color='DC2626' if a == 0 else MUTED, font=MONO))]]))
    last.append(text(sl, QX, 5.1, QW, 0.28, [[('Inst. memory (ROM) 804 byte', dict(size=11, bold=True))]], align='c'))
    v = 1.45 * 428 / 804
    last += [box(sl, QX, 5.4, QW, 1.45 - v, [[('빈 공간', dict(size=11, color=MUTED))]], line='9CA3AF', dash='dash', align='c'),
             box(sl, QX, 5.4 + 1.45 - v, QW, v, [[('.text', dict(size=17, bold=True, color='64748B'))], [('428 byte', dict(size=12))]],
                 fill='E2E8F0', line='64748B', lw=1.5, align='c')]
    for a, t in ((1.45 - v, '0x1ac'), (1.45, '0x0 ← PC 시작')):
        last.append(text(sl, QX + QW + 0.08, 5.4 + a - 0.13, 1.3, 0.26, [[(t, dict(size=10, color=MUTED, font=MONO))]]))
    box(sl, 0.35, 5.4, 3.65, 1.45, [[('func.c에서는', dict(size=13, bold=True))],
                                    [('전역 변수 없음 → .data · .bss 0 byte', dict(size=12))],
                                    [('malloc 없음 → heap 없음', dict(size=12))],
                                    [('ROM과 RAM이 분리되어 주소가 각각 0부터', dict(size=12))]], fill='F8FAFC', line='CBD5E1', margin=0.14)
    last.append(sl.shapes[len(sl.shapes) - 1])
    an = Anim()
    for ck in ('slate', 'amber', 'green', 'red', 'blue'):
        an.click(ins=[hl[ck]] + R[ck] + ([R['gap']] if ck == 'red' else []))
    an.click(ins=last)
    build_timing(sl, an)


def MEM_STACK():
    sl = prs.slides.add_slide(BLANK)
    header(sl, '메모리 할당  ·  함수별 stack frame', '함수를 부르면 sp를 48 byte 내려 공간을 잡고, return하면 sp를 올려 돌려준다')
    chip(sl, '메모리 할당')
    # 왼쪽 : 단계
    st = [('slate', '시작', 'li    sp, 256', 'sp = 256', 'RAM 끝 주소에서 시작'), ('blue', 'main', 'addi  sp, sp, -48', 'sp = 208', 'main frame 할당'),
          ('green', 'bubble_sort 호출', 'addi  sp, sp, -48', 'sp = 160', 'bubble_sort frame 할당'),
          ('amber', 'swap 호출', 'addi  sp, sp, -48', 'sp = 112', 'swap frame 할당'),
          ('red', 'swap return', 'addi  sp, sp, +48', 'sp = 160', 'swap frame 해제, 다음 호출 때 다시 사용')]
    L = []
    for k, (ck, t, asm, r, d) in enumerate(st):
        c, tint, _ = PAL[ck]
        y = 1.68 + k * 1.05
        L.append([box(sl, 0.4, y, 5.35, 0.93, '', fill=tint, line=c, lw=1.5, shape=RR, radius=0.08),
                  box(sl, 0.55, y + 0.27, 0.38, 0.38, str(k + 1), fill=c, color='FFFFFF', size=14, bold=True, align='c', margin=0,
                      shape=MSO_SHAPE.OVAL),
                  text(sl, 1.1, y + 0.1, 2.9, 0.36, [[(t, dict(size=15, bold=True))]]),
                  text(sl, 1.1, y + 0.48, 3.2, 0.32, [[(d, dict(size=11, color='4B5563'))]]),
                  text(sl, 3.45, y + 0.1, 2.2, 0.36, [[(asm.replace(' ', ' '), dict(size=12, bold=True, font=MONO))]], align='r'),
                  text(sl, 4.1, y + 0.46, 1.55, 0.36, [[(r, dict(size=14, bold=True, color=c, font=MONO))]], align='r')])
    text(sl, 0.4, 1.3, 5, 0.3, [[('sp가 움직이는 순서', dict(size=15, bold=True))]])
    # 가운데 : RAM
    BX, BW, T0, HH = 6.95, 3.3, 1.68, 5.25
    Y = lambda a: T0 + (256 - a) * HH / 256
    text(sl, BX, 1.3, BW, 0.3, [[('Data memory 256 byte', dict(size=15, bold=True))]], align='c')
    box(sl, BX, T0, BW, HH, '', line='9CA3AF', dash='dash')
    text(sl, BX, Y(40), BW, 0.4, [[('안 쓰는 공간', dict(size=12, color=MUTED))]], align='c')
    F_ = []
    for a, ck, n, body in ((256, 'blue', 'main', 'ra · s0  |  lui  |  data[0~5]'), (208, 'green', 'bubble_sort', 'ra · s0  |  j · i  |  arr · num'),
                           (160, 'amber', 'swap', 'ra · s0  |  temp  |  a · b')):
        c, tint, _ = PAL[ck]
        F_.append(box(sl, BX, Y(a), BW, Y(a - 48) - Y(a), [[(n + ' frame', dict(size=15, bold=True, color=c))], [(body, dict(size=12, font=MONO))]],
                      fill=tint, line=c, lw=1.75, align='c'))
    freed = box(sl, BX, Y(160), BW, Y(112) - Y(160), [[('해제된 swap frame', dict(size=13, color=MUTED))]], fill='F3F4F6', line='DC2626', lw=1.75,
                dash='dash', align='c')
    for a in (256, 208, 160, 112, 0):
        text(sl, BX - 0.62, Y(a) - 0.13, 0.54, 0.26, [[(str(a), dict(size=12, color=MUTED, font=MONO))]], align='r')
    SP = [[arrow(sl, BX + BW + 0.55, Y(a), BX + BW + 0.04, Y(a), 'DC2626', w=3),
           text(sl, BX + BW + 0.6, Y(a) - 0.16, 0.4, 0.32, [[('sp', dict(size=15, bold=True, color='DC2626', font=MONO))]])]
          for a in (256, 208, 160, 112, 160)]
    # 오른쪽 : 배치 규칙
    text(sl, 11.35, 2.35, 1.75, 0.3, [[('frame 안의 순서', dict(size=13, bold=True))]])
    for k, (t, d) in enumerate((('ra · s0', '돌아갈 정보'), ('지역 변수', 'int = 4 byte'), ('받은 인자', 'a0 · a1 복사'))):
        box(sl, 11.35, 2.75 + k * 0.72, 1.65, 0.66, [[(t, dict(size=13, bold=True))], [(d, dict(size=10, color='4B5563'))]],
            fill='F8FAFC', line='CBD5E1', align='c')
    text(sl, 11.35, 5.1, 1.7, 1.2, [[('sp는 16 byte 단위로', dict(size=11))], [('움직인다', dict(size=11))], [('48 = 16 × 3', dict(size=12, bold=True))]], anchor='t')
    an = Anim()
    an.click(ins=L[0] + SP[0])
    an.click(ins=L[1] + SP[1] + [F_[0]], outs=SP[0])
    an.click(ins=L[2] + SP[2] + [F_[1]], outs=SP[1])
    an.click(ins=L[3] + SP[3] + [F_[2]], outs=SP[2])
    an.click(ins=L[4] + SP[4] + [freed], outs=SP[3] + [F_[2]])
    build_timing(sl, an)


renum = lambda: prs.part.rename_slide_parts([s.get(qn('r:id')) for s in sldIdLst])
renum()                                              # 삭제 뒤 파일 이름이 겹치지 않게
N0 = len(sldIdLst)
links = AGENDA(); SPEC(); MEM_MAP(); MEM_STACK()
for k, s in enumerate(list(sldIdLst)[N0:]):
    sldIdLst.remove(s)
    sldIdLst.insert(1 + k, s)

renum()
# 목차 -> 해당 슬라이드 링크 (번호는 1부터)
find = lambda key: next(i for i, s in enumerate(prs.slides) if i > 4 and any(x.has_text_frame and key in x.text_frame.text for x in s.shapes))
TY = [5 + 2 * k for k in range(9)]
FC = [find('main 진입과 stack frame'), find('bubble_sort 호출과 frame 생성'), find('안쪽 루프 1회전'), find('swap 호출 → frame'), find('바깥 루프 j++')]
for (card, subs), first, sub in zip(links, (2, 3, TY[0], FC[0]), ([], [], TY, FC)):
    card.click_action.target_slide = prs.slides[first]
    for b, i in zip(subs, sub):
        b.click_action.target_slide = prs.slides[i]
print('목차 링크', TY, FC)

# PowerPoint 구역
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
ids = [s.get('id') for s in sldIdLst]
cuts = [('작업 메모', 0, 1), ('목차', 1, 2), ('1 스펙', 2, 3), ('2 메모리 할당', 3, 5), ('3 타입별 동작', 5, FC[0]), ('4 func.c 전체 동작', FC[0], len(ids) - 1),
        ('작업용 리포트', len(ids) - 1, len(ids))]
pe = prs.part._element
xl = pe.find(qn('p:extLst'))
if xl is None:
    xl = etree.SubElement(pe, qn('p:extLst'))
for e in list(xl):
    if e.get('uri') == '{521415D9-36F7-43E2-AB2F-B90AF26B5E84}':
        xl.remove(e)
ext = etree.Element(qn('p:ext'), uri='{521415D9-36F7-43E2-AB2F-B90AF26B5E84}')
xl.insert(0, ext)
sec = etree.SubElement(ext, f'{{{P14}}}sectionLst', nsmap={'p14': P14})
import uuid
for n, a, b in cuts:
    s = etree.SubElement(sec, f'{{{P14}}}section', name=n, id='{' + str(uuid.uuid4()).upper() + '}')
    l = etree.SubElement(s, f'{{{P14}}}sldIdLst')
    for i in ids[a:b]:
        etree.SubElement(l, f'{{{P14}}}sldId', id=i)
