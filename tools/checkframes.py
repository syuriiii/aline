import subprocess,numpy as np,sys
S='/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad'
def fr(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=54:96,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,96,54).astype(float)
fps=24000/1001
for v in sys.argv[1:]:
    g={'S':S}; exec(open(f'{S}/proj4/config_{v}.py').read(),g)
    a=fr(f'{S}/proj4/decup/{v}.mp4'); b=fr(f'{S}/out4/aline_{v}.mp4'); n=min(len(a),len(b))
    dt=np.abs(a[:n,:48]-b[:n,:48]).mean(axis=(1,2))
    bad=[];fora=[];lip=[]
    for i in range(n):
        t=i/fps; inb=[x for x in g['BROLLS'] if round(x[0]*fps)<=i<round(x[1]*fps)]
        if inb and dt[i]<8: bad.append(round(t,3))
        if not inb and dt[i]>8: fora.append(round(t,3))
        if inb and inb[0][3]=='split':
            e=[np.abs(b[i,48:96]-a[j,10:58]).mean() for j in (i-1,i,i+1) if 0<=j<n]; lip.append(int(np.argmin(e))-1)
    print(v,len(a),len(b),'apresentador dentro:',bad,'broll fora:',fora,'labial:',{k:lip.count(k) for k in set(lip)})
