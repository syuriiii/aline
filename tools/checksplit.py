import subprocess,numpy as np,sys,runpy
S='/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
def frames(f,vf):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',vf+',scale=54:48,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(a,np.uint8).reshape(-1,48,54).astype(float)
for c in sys.argv[1:]:
    cfg=runpy.run_path(f'{S}/proj4/config_{c}.py',init_globals={'S':S})
    Y=cfg['SPLIT_FACE_Y']
    o=frames(f'{S}/out4/aline_{c}.mp4','crop=1080:960:0:960')
    d=frames(f'{S}/proj4/decup/{c}.mp4',f'crop=1080:960:0:{Y}')
    n=min(len(o),len(d)); fps=24000/1001
    for a,b,f,m,*_ in cfg['BROLLS']:
        if m!='split': continue
        i0,i1=int(np.ceil(a*fps)),int(b*fps)
        off={}
        frz=[]
        for i in range(i0+1,min(i1,n)):
            e=[np.abs(o[i]-d[i+k]).mean() if 0<=i+k<n else 999 for k in (-1,0,1)]
            off[(-1,0,1)[int(np.argmin(e))]]=off.get((-1,0,1)[int(np.argmin(e))],0)+1
            if np.abs(o[i]-o[i-1]).mean()<0.05 and np.abs(d[i]-d[i-1]).mean()>=0.05: frz.append(round(i/fps,3))
        print(c,f,f'{a}-{b}','offset',off,'congelados',frz)
