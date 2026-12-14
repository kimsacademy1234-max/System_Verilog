import sys
from PIL import Image
for n,g in enumerate(sys.argv[1:]):
    g=g.split(','); W=Image.new('RGB',(1500,850*len(g)))
    for k,i in enumerate(g): W.paste(Image.open(f'q{i}.png').convert('RGB').resize((1500,844),Image.LANCZOS),(0,850*k))
    W.save(f'qs{n}.png')
