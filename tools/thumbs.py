# uso: thumbs.py OUT.jpg label:uuid:o ...   (o = h|v|s)
import sys, subprocess, os, tempfile
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; items=[a.split(':') for a in sys.argv[2:]]
d=tempfile.mkdtemp(dir=os.path.dirname(out))
ims=[]
for lab,u,o in items:
    orient={'h':'horizontal','v':'vertical','s':'square'}[o]
    p=f'{d}/{lab}.jpg'
    subprocess.run(['curl','-sL','-o',p,f'https://videocdn.cdnpk.net/videos/{u}/{orient}/thumbnails/small.jpg'])
    try: im=Image.open(p).convert('RGB')
    except Exception: im=Image.new('RGB',(320,180),'gray')
    im.thumbnail((320,240)); c=Image.new('RGB',(320,260),'black'); c.paste(im,(0,20))
    ImageDraw.Draw(c).text((4,2),lab,fill='yellow',font=ImageFont.load_default(16) if hasattr(ImageFont,'load_default') else None)
    ims.append(c)
cols=5; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(320*cols,260*rows),'black')
for i,c in enumerate(ims): S.paste(c,((i%cols)*320,(i//cols)*260))
S.save(out,quality=85)
