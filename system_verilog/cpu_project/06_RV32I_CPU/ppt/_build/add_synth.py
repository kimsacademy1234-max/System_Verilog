import copy, sys, uuid
src_txt=open('add_overview.py',encoding='utf8').read()
IMG='/tmp/claude-1000/-mnt-d-26-AI-CAMP-2-System-Verilog-system-verilog-cpu-project-06-RV32I-CPU-ppt/e22b299c-dbb4-4fd1-96ec-2f47924644bf/images/'
exec(src_txt[:src_txt.index('# ----------------')])
def st(i,sid,*rows): paras(by(S[i-1])[sid]._element.txBody, rows)
def r(i,a,b):
    k=0
    for body in walk(S[i-1].shapes):
        for t in body.iter(qn('a:t')):
            if a in (t.text or ''): t.text=t.text.replace(a,b); k+=1
    if not k: print('못 찾음',i,a)
r(3,'11,492','10,896'); r(3,'Critical path 14.8 ns, 합성 직후 추정값','LUT 52% 사용, WNS -7.071 ns (100 MHz)')
r(4,'합성 후 LUT 사용량','전체 LUT 사용량'); r(4,'11,492개 중','Vivado 합성 결과')
st(4,18,['LUT 10,896   52%']); st(4,20,['전체 20,800개 중  ·  FF 2,080개 (5%)'])
x=by(S[3]); w=4.75*.5238; x[18].width=E(w); x[19].left=E(.4+w); x[19].width=E(4.75-w)
r(4,'Critical path 14.8 ns (lw)','WNS -7.071 ns (100 MHz)'); r(4,'합성 직후 추정값','필요 주기 약 17.1 ns')
r(4,'func.c ROM','계층 유지 합성 기준'); r(4,'전체 합성에서는 10,669개','계층 유지 합성 시 Data memory 10,669개')
r(65,'합성 시 Data memory가 LUT의 93% 차지, byte bank 분리 후 전체 LUT 11,492개 → 936개','합성 LUT 10,896개 (52%), WNS -7.071 ns, byte bank 분리 시 LUT 92% 감소')
r(66,'LUT 11,492개 → 936개','LUT 92% 감소'); r(66,'Critical path 14.8 ns, 5.1 ns 초과','WNS -7.071 ns, 필요 주기 17.1 ns'); r(66,'bank 분리 후 14.2 ns','bank 분리 후에도 초과')
r(66,'SoC에서 진행','출력 추가 후 합성 완료'); r(66,'Data memory + CPU + Instruction memory','동일 조건 비교 : 계층 유지, clock 제약 없음')
r(67,'합성 결과 14.8 ns','WNS -7.071 ns')
a=src_txt.index("K, G1, INK ="); b=src_txt.index("H(0.4, 1.0, 12.53, '설계 목적')"); exec(src_txt[a:b].replace('src = S[2]','src = S[3]'))
for y,h,t,sub,n,ih,head,ls in [
 (1.0,1.64,'계층별 자원 사용량','',1,1.138,'LUT 10,896개 · FF 2,080개',['FF : Data memory 2,048 + PC 32','CPU 8,001개에 Data memory 쓰기 선택 회로 포함','계층 최적화 과정에서 CPU 쪽으로 집계']),
 (2.82,2.35,'자원 사용률','Post-Synthesis',2,1.9,'LUT 사용률 52%',['Data memory가 FF로 분해, 선택 회로가 LUT 사용','계층 유지 합성 시 모듈별 LUT','Data memory 10,669 · CPU 765 · Instruction memory 58']),
 (5.35,1.64,'Timing','clock 100 MHz',3,1.147,'100 MHz 동작 불가',['WNS -7.071 ns → 필요 주기 약 17.1 ns (약 58 MHz)','Setup 위반 2,144개, Hold 위반 0개'])]:
    H(0.4,y,7.6,t,sub); p=N.shapes.add_picture(IMG+f'{n}.png',E(0.4),E(y+.48),height=E(ih))
    text(8.3,y,4.63,h,[],fill='F3F3F3'); text(8.5,y+.12,4.3,.38,[[(head,16,K,True)]]); text(8.5,y+.56,4.35,h-.6,[[(l,12,INK,False)] for l in ls],anc='t')
L=P.slides._sldIdLst; e=list(L)[-1]; L.remove(e); L.insert(4,e); S.insert(4,N)
for k,q in enumerate(N.shapes): q._element.find('.//'+qn('p:cNvPr')).set('id',str(k+2))
d=nm(N); o=nm(src); paras(d['!!navno']._element.txBody,[['1-3']])
paras([q for q in N.shapes if q.name=='Rectangle 9' and q.top<E(.5)][0]._element.txBody,[['합성 결과']])
for c in '12345A': d[f'!!nav{c}'].click_action.target_slide=o[f'!!nav{c}'].click_action.target_slide
for k,s in enumerate(S,1):
    z=nm(s).get('!!navpage')
    if z is not None:
        for f in z._element.iter(qn('a:fld')): f.find(qn('a:t')).text=str(k)
P14='{http://schemas.microsoft.com/office/powerpoint/2010/main}'; secs=list(P.part._element.iter(P14+'section'))
for c in secs:
    for z in list(c.iter(P14+'sldId')):
        if z.get('id')==str(N.slide_id): z.getparent().remove(z)
l=secs[[c.get('name')[:2] for c in secs].index('1 ')].find(P14+'sldIdLst'); z=l.makeelement(P14+'sldId',{'id':str(N.slide_id)}); l.append(z)
s=S[1]; ref=[q for q in s.shapes if q.has_text_frame and q.text_frame.text.startswith('1-2')][0]; e=copy.deepcopy(ref._element); ref._element.addnext(e); i=max(q.shape_id for q in s.shapes)+1
e.nvSpPr.cNvPr.set('id',str(i)); e.nvSpPr.cNvPr.set('name',f'Rectangle {i-1}'); q=by(s)[i]; paras(e.txBody,[['1-3   ','합성 결과']]); q.top=ref.top+E(.29); q.click_action.target_slide=N
P.save(sys.argv[2]); print(len(P.slides))
