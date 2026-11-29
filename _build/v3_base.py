# 사용자가 고친 v2 를 그대로 열어서 피드백 반영 → v3 저장
import copy
exec(open("/home/yns2027/System_Verilog/_build/helpers.py", encoding="utf-8").read())

SRC = "/home/yns2027/System_Verilog/_build/v3_cur.pptx"
OUT = "/home/yns2027/System_Verilog/homework/uvm/UART_Loopback_UVM_검증_정안성_v3.pptx"
prs = Presentation(SRC)
PAGE = [0]


def at(sh, x, y, tol=4):
    return abs(sh.left - px(x)) <= px(tol) and abs(sh.top - px(y)) <= px(tol)


def is_header(sh):
    return at(sh, 40, 26) or at(sh, 56, 19) or at(sh, 960, 12) or at(sh, 40, 42) or at(sh, 1180, 688)


def header_shape(s, x, y):
    for sh in s.shapes:
        if at(sh, x, y):
            return sh
    return None


def set_text(sh, text):
    """첫 run 서식 유지하며 텍스트 교체"""
    tf = sh.text_frame
    p0 = tf.paragraphs[0]
    runs = p0.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
    else:
        p0.text = text
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)


def set_title(s, text):
    sh = header_shape(s, 40, 42)
    if sh is not None:
        set_text(sh, text)
    else:
        T(s, 40, 42, 1200, 46, text, size=24, color=INK, anchor=MSO_ANCHOR.MIDDLE)


def set_crumb(s, text):
    sh = header_shape(s, 56, 19)
    if sh is not None:
        set_text(sh, text)


def clear(s, keep_pictures=True):
    for sh in list(s.shapes):
        if is_header(sh):
            continue
        if keep_pictures and sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            continue
        sh._element.getparent().remove(sh._element)


def add_header(s, section, title):
    R(s, 40, 26, 9, 9, fill=TEAL, line=None, shape=MSO_SHAPE.OVAL)
    T(s, 56, 19, 600, 22, section, size=11, bold=True, color=INK)
    T(s, 960, 12, 280, 18, TAG, size=9, color=LGRAY, align=PP_ALIGN.RIGHT)
    T(s, 40, 42, 1200, 46, title, size=24, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    T(s, 1180, 688, 60, 18, "00", size=9, color=LGRAY, align=PP_ALIGN.RIGHT)


def core(s, content, label="핵심", fill=TEAL):
    RR(s, 40, 104, 78, 34, fill=fill, line=None, radius=0.3, content=label, size=13, color=WHITE, bold=True)
    RR(s, 128, 92, 1112, 58, fill=TEAL_L, line=None, radius=0.25, content=content, size=13,
       align=PP_ALIGN.LEFT, margin=14, spacing=1.05)


def new_slide_at(index0):
    """빈 슬라이드를 만들어 index0 (0 부터) 위치로 이동"""
    s = prs.slides.add_slide(prs.slide_layouts[6])
    lst = prs.slides._sldIdLst
    el = lst[-1]
    lst.remove(el)
    lst.insert(index0, el)
    return s


def slide_list():
    return list(prs.slides)


def find(pred):
    for i, s in enumerate(prs.slides):
        txt = " ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        if pred(txt):
            return i, s
    raise ValueError("slide not found")


def has(t, *keys):
    return all(k in t for k in keys)


def port(s, x, y, kind, color):
    """kind : ap (analysis port ◆), imp (○), sip (■ seq_item_port), exp (● export)"""
    d = 14
    if kind == "ap":
        R(s, x - d / 2, y - d / 2, d, d, fill=color, line=None, shape=MSO_SHAPE.DIAMOND)
    elif kind == "imp":
        R(s, x - d / 2, y - d / 2, d, d, fill=WHITE, line=color, lw=2, shape=MSO_SHAPE.OVAL)
    elif kind == "sip":
        R(s, x - d / 2, y - d / 2, d, d, fill=color, line=None, shape=MSO_SHAPE.RECTANGLE)
    else:
        R(s, x - d / 2, y - d / 2, d, d, fill=color, line=None, shape=MSO_SHAPE.OVAL)


