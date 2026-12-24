import sys,json,subprocess,io
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; ids=sys.argv[2:]
f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',22)
tiles=[]
for i in ids:
    d=json.loads(subprocess.run(['curl','-s',f'https://api.magnific.com/v1/videos/{i}'],capture_output=True,text=True).stdout)
    d=d.get('data',d)
    th=[t['url'] for t in d.get('thumbnails',[]) if 'large' in t['url']]
    im=Image.open(io.BytesIO(subprocess.run(['curl','-s',th[0]],capture_output=True).stdout)).convert('RGB')
    im.thumbnail((400,400)); c=Image.new('RGB',(400,400),'gray'); c.paste(im,((400-im.width)//2,(400-im.height)//2))
    ImageDraw.Draw(c).text((6,6),i,font=f,fill='yellow',stroke_width=2,stroke_fill='black'); tiles.append(c)
n=len(tiles); cols=min(n,5); rows=(n+cols-1)//cols
S=Image.new('RGB',(cols*400,rows*400))
for k,t in enumerate(tiles): S.paste(t,((k%cols)*400,(k//cols)*400))
S.save(out)
