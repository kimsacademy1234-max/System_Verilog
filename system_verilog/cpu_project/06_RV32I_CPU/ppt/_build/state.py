# 클릭 n 번 뒤 화면만 남긴 확인용 사본   python3 state.py in.pptx out.pptx slide:click ...
import sys
from pptx import Presentation
p='{http://schemas.openxmlformats.org/presentationml/2006/main}'
P=Presentation(sys.argv[1]); L=P.slides._sldIdLst; S=list(P.slides); ids=list(L)
import copy
for a in sys.argv[3:]:
    i,n=map(int,a.split(':')); s=S[i-1]; tm=s._element.find(p+'timing'); vis={}
    main=next(c for c in tm.iter(p+'cTn') if c.get('nodeType')=='mainSeq')
    for q,cl in enumerate(main.find(p+'childTnLst')):
        for c in cl.iter(p+'cTn'):
            if c.get('presetClass'):
                sp=int(next(c.iter(p+'spTgt')).get('spid')); e=c.get('presetClass')=='entr'
                vis.setdefault(sp,not e)
                if q<n: vis[sp]=e
    for x in list(s.shapes):
        if vis.get(x.shape_id,True) is False: x._element.getparent().remove(x._element)
    s._element.remove(tm)
P.save(sys.argv[2])
