# corta la voz por frases y calcula tiempos -> vo/voz.wav, vo/t.json
import json,subprocess,numpy as np,soundfile as sf
from guion import G
SR=44100
def load(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'vo/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32)
out=[];chunks=[];t=.35;chunks.append((0,np.zeros(1,np.float32)))
for n,L in G:
    a=load(n);al=json.load(open(f'vo/{n}.json'));ch=al['characters'];s0=al['character_start_times_seconds'];e0=al['character_end_times_seconds']
    full=''.join(ch);p=0;sp=[]
    for x,_ in L:
        i=full.index(x,p);p=i+len(x);sp.append((s0[i],e0[p-1],i,p))
    env=np.sqrt(np.convolve(a**2,np.ones(441)/441,'same'))
    for k,((x,g),(s,e,i,j)) in enumerate(zip(L,sp)):
        g=g if g>=3 else g*.82
        # borde en el punto mas silencioso entre frases
        lo=(sp[k-1][1]+s)/2 if k else max(0,s-.08); hi=(e+sp[k+1][0])/2 if k+1<len(L) else len(a)/SR
        A=int(max(0,lo)*SR);B=int(min(hi*SR,len(a)));w=env[A:B];nz=np.where(w>.006)[0]
        if len(nz):B2=min(B,A+nz[-1]+3000);A2=max(A,A+nz[0]-1500)
        else:A2,B2=A,B
        c=a[A2:B2].copy();f=300;c[:f]*=np.linspace(0,1,f);c[-1200:]*=np.linspace(1,0,1200)
        chunks.append((t,c));base=t-A2/SR
        words=[];st=None
        for q in range(i,j+1):
            if q<j and full[q]!=' ':
                if st is None:st=q
            elif st is not None:words.append((full[st:q],round(base+s0[st],3),round(base+e0[q-1],3)));st=None
        d=len(c)/SR;out.append(dict(act=n,k=k,x=x,t=round(t,3),d=round(d,3),g=g,w=words));t+=d+g
    t+=.5
T=t;v=np.zeros(int(T*SR)+SR,np.float32)
for s,c in chunks:i=int(s*SR);v[i:i+len(c)]+=c
sf.write('vo/voz.wav',v,SR);json.dump(dict(total=T,L=out),open('vo/t.json','w'),ensure_ascii=False)
print(T)
for o in out:print(o['act'],o['k'],o['t'],o['d'],o['x'][:50])
