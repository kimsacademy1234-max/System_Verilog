import sys
from PIL import Image
out,*n=sys.argv[1:]; c=3
W=Image.new('RGB',(c*810,-(-len(n)//c)*460),'red')
for i,f in enumerate(n): W.paste(Image.open(f'q{f}.png').convert('RGB').resize((806,453),Image.LANCZOS),(i%c*810,i//c*460))
W.save(out)
