import sys
from pptx import Presentation
from lxml import etree
A=Presentation(sys.argv[1]); B=Presentation(sys.argv[2]); a={s.slide_id:(i,s) for i,s in enumerate(A.slides,1)}
def tx(x): return x.text_frame.text if x.has_text_frame else ('TBL '+'|'.join(c.text for r in x.table.rows for c in r.cells) if getattr(x,'has_table',0) and x.has_table else '')
print(len(A.slides),len(B.slides))
for j,s in enumerate(B.slides,1):
    if s.slide_id not in a: print(j,'NEW',s.slide_id,[tx(x)[:60] for x in s.shapes if tx(x)][:40]); continue
    i,o=a[s.slide_id]; u={x.shape_id:x for x in o.shapes}; v={x.shape_id:x for x in s.shapes}; d=[]; m=0
    for k in u:
        if k not in v: d.append(('del',tx(u[k])[:60])); continue
        if tx(u[k])!=tx(v[k]): d.append(('txt',tx(u[k])[:260],'=>',tx(v[k])[:260]))
        if [u[k].left,u[k].top,u[k].width,u[k].height]!=[v[k].left,v[k].top,v[k].width,v[k].height]: m+=1
    d+=[('add',tx(v[k])[:80]) for k in v if k not in u]
    if m: d.append(f'move x{m}')
    g=lambda s:[etree.tostring(e) for e in s._element if e.tag.endswith(('timing','AlternateContent','transition'))]
    if g(o)!=g(s): d.append('ANIM')
    if i!=j or d: print(j,'<-',i,d[:30],len(d))
print('deleted',[v[0] for k,v in a.items() if k not in {s.slide_id for s in B.slides}])
