import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
import glob
d=glob.glob('../../.cache/kokoro-js/package/voices')[0]
V=lambda n:np.fromfile(f'{d}/{n}.bin',dtype=np.float32).reshape(-1,1,256)
GIRL=(V('ef_dora')*.6+V('af_heart')*.4,1.17);PAPA=(V('em_alex')*.8+V('am_michael')*.2,.93)
k=Kokoro('../../.cache/kokoro.onnx','../../.cache/voices.npz')
L=[("Algo debajo de mi cama me agarró el pie.",1.0,.25,1),
("Grité: ¡Papá!",1.0,.25,1),
("Ya voy. Ábreme la puerta.",1.0,.3,1),
("Pero la mano no me soltaba.",.98,.3,1),
 ("Papá está de viaje.",.92,.55,1),
("Miré debajo de la puerta.",.95,.25,1),("Había luz. Pero no había pies.",.92,.45,1),
("Ya voy. Ábreme la puerta.",1.0,.3,1),
("Repetía lo mismo. Con la misma voz.",.95,.4,1),
("La manija empezó a girar.",.95,.35,1),
("Y la mano me jaló hacia abajo.",.95,.5,1),
("Debajo de la cama, dos ojos me miraban.",.92,.4,1),
("Quise gritar. Pero vi su pulsera.",.92,.35,1),
("Se la hice yo, a los cuatro años.",.92,.4,1),
("Era mi monstruo. El que dibujaba de chiquita.",.92,.45,1),
("Yo dejé de creer en él.",.88,.35,1),("Él nunca dejó de cuidarme.",.86,.6,1),
("Unos dedos larguísimos entraron a buscarme.",.92,.35,1),
("Mi monstruo me tapó, y rugió.",.92,1.0,1),
("Todo quedó en silencio.",.88,.5,1),
("En la mañana, tocaron la puerta.",.93,.45,1),
("Hija, ya llegué. Ábreme la puerta.",1.0,.35,1),
("Corrí a abrirle.",.95,.3,1),
("Y la mano, me agarró el pie.",.86,.8,1),
("¿Abro la puerta? Comenta sí o no.",.95,1.5,1)]
GAP=1.1
out=[];t=.12;sr=24000;tr=[np.zeros(int(.12*sr))]
for i,(x,s,g,p) in enumerate(L):
    vc,p=PAPA if i in(2,7,21) else GIRL
    a,sr=k.create(x,voice=vc,speed=(s if i==0 else s*.93)/p,lang='es-419')
    if p!=1:a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a)
    nz=np.where(np.abs(a)>.012)[0];a=a[max(0,nz[0]-600):nz[-1]+1500];a=a*np.minimum(1,np.arange(len(a),0,-1)/600)
    a=a/np.sqrt((a**2).mean())*.09
    n=int(g*GAP*sr);out.append(dict(i=i,t=round(t,3),d=round(len(a)/sr,3),x=x));tr+=[a,np.zeros(n)];t+=(len(a)+n)/sr
w=np.concatenate(tr);sf.write('vo/vo.wav',w/np.abs(w).max()*.9,sr);json.dump(dict(lines=out,total=len(w)/sr),open('vo/t.json','w'),ensure_ascii=False)
print([(o['i'],round(o['t'],1),round(o['d'],1)) for o in out],len(w)/sr)
