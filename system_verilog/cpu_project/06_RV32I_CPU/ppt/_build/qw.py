from PIL import Image
for n,g in enumerate((['R','I','IL'],['S','B'],['JAL','JALR'])):
    I=[Image.open(f'wave4/{k}.png') for k in g]
    W=Image.new('RGB',(max(i.width for i in I),sum(i.height+10 for i in I)),'white'); y=0
    for i in I: W.paste(i,(0,y)); y+=i.height+10
    W.save(f'qw{n}.png')
