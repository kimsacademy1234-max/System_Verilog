# v6 -> v7 : 3-0 블록도 GIF 를 클릭할 때마다 다음 신호 경로로 전환
import copy, sys
from pptx import Presentation
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
P = Presentation(sys.argv[1]); s = P.slides[6]; assert '전체 블록도' in s.shapes[0].text_frame.text
D = '../../../04_RV32I_CPU/img/gif_1.8x/00_Overall_steps/%d.gif'
N = ['전체 경로', '1 명령어 인출 · 분배', '2 연산', '3 메모리 접근', '4 Write-back', '5 다음 PC 결정', '6 제어 신호', '전체 경로 (마무리)']
pic = [x for x in s.shapes if x.shape_id == 5][0]._element; old = pic.find('.//' + qn('a:blip')).get(qn('r:embed'))
at, ids = pic, []
for k, name in enumerate(N):
    e = pic if k == 0 else copy.deepcopy(pic)
    e.find('.//' + qn('a:blip')).set(qn('r:embed'), s.part.get_or_add_image_part(D % (k % 7))[1])
    c = e.find('.//' + qn('p:cNvPr')); c.set('name', 'datapath ' + name); c.set('descr', '전체 블록도 : ' + name)
    if k: c.set('id', str(50 + k)); ids.append(50 + k); at.addnext(e); at = e
s.part.drop_rel(old)
n = iter(range(3, 999)); cond = lambda d: f'<p:stCondLst><p:cond delay="{d}"/></p:stCondLst>'
eff = ''.join(f'''<p:par><p:cTn id="{next(n)}" fill="hold">{cond('indefinite')}<p:childTnLst><p:par><p:cTn id="{next(n)}" fill="hold">{cond(0)}<p:childTnLst>
<p:par><p:cTn id="{next(n)}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect">{cond(0)}<p:childTnLst><p:set><p:cBhvr><p:cTn id="{next(n)}" dur="1" fill="hold">{cond(0)}</p:cTn><p:tgtEl><p:spTgt spid="{i}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>''' for i in ids)
s._element.append(parse_xml(f'''<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{eff}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'''))
P.save(sys.argv[2])
