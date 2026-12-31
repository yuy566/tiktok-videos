# hoja de contacto: un fotograma por plano (reparte en 4 procesos)
import sys;from planos import *
from multiprocessing import Pool
O=sys.argv[1]
def one(i):
    t0=TS[i];t1=TS[i+1] if i+1<len(PL) else TOT;s=S.Surface(480,270);c=s.getCanvas();c.scale(.25,.25)
    try:cuadro(c,t0+(t1-t0)*.7,i)
    except Exception as e:
        import traceback;return i,None,traceback.format_exc()[-300:]
    tx(c,f'{i} {t0:.0f}s',90,60,50,F('#ff4040'),'mono',0);return i,s.makeImageSnapshot().toarray(colorType=S.kRGBA_8888_ColorType),None
if __name__=='__main__':
    print(len(PL),'planos; min dur',min((TS[i+1]-TS[i],i) for i in range(len(PL)-1)),'max',max((TS[i+1]-TS[i],i) for i in range(len(PL)-1)))
    with Pool(4) as p:r=p.map(one,range(len(PL)))
    for i,a,e in r:
        if e:print(i,e)
    N=42
    for g in range(0,len(r),N):
        s=S.Surface(480*6,270*7)
        for j,(i,a,e) in enumerate(r[g:g+N]):
            if a is not None:s.getCanvas().drawImage(img(a),(j%6)*480,(j//6)*270)
        s.makeImageSnapshot().save(f'{O}/h{g//N}.jpg',S.kJPEG,85)
