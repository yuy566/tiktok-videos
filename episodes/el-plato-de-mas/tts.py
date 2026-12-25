import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
import glob
d=glob.glob('../../.cache/kokoro-js/package/voices')[0]
V=lambda n:np.fromfile(f'{d}/{n}.bin',dtype=np.float32).reshape(-1,1,256)
GIRL=(V('ef_dora')*.6+V('af_heart')*.4,1.17);MOM=(V('ef_dora')*.5+V('af_heart')*.5,.97);LEO=(V('ef_dora')*.6+V('em_alex')*.4,1.36)
k=Kokoro('../../.cache/kokoro.onnx','../../.cache/voices.npz')
L=[("Mamá le sirve la cena a alguien que no existe.",.93,.3,1),
("Cada noche. En la misma silla vacía.",.92,.4,1),
("Y a mí, nunca me sirve nada.",.88,.5,1),
("Le pregunté para quién era.",.93,.25,1),("No me respondió.",.86,.5,1),
("Mi hermano Leo tampoco me habla.",.92,.25,1),("Desde hace un año.",.86,.55,1),
("Así que hoy, llené el suelo de harina.",.93,.5,1),
("Y aparecieron huellas.",.88,.3,1),("Pero no había nadie.",.86,.55,1),
("Las seguí, una por una.",.88,.7,1),("Terminaban justo debajo de mí.",.88,.6,1),
("Miré mis zapatos.",.9,.25,1),("Estaban llenos de harina.",.86,.6,1),
("Las huellas eran mías.",.84,.7,1),
("Junto al plato, había una foto.",.9,.35,1),("Era yo.",.8,.7,1),
("Mamá encendió una vela, y susurró:",.9,.3,1),
("Feliz cumpleaños, mi niña. Te guardé tu lugar.",.84,.7,.95),
("Entonces, me senté en mi silla.",.88,.45,1),
("Y Leo, me miró.",.84,.7,1),
("Mamá. Ella está aquí.",.84,1.0,1.17),
("¿Leo puede verla? Comenta sí o no.",.95,1.5,1)]
GAP=1.1
out=[];t=.12;sr=24000;tr=[np.zeros(int(.12*sr))]
for i,(x,s,g,p) in enumerate(L):
    vc,p=MOM if i==18 else LEO if i==21 else GIRL
    a,sr=k.create(x,voice=vc,speed=(s if i==0 else s*.93)/p,lang='es-419')
    if p!=1:a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a)
    nz=np.where(np.abs(a)>.012)[0];a=a[max(0,nz[0]-600):nz[-1]+1500];a=a*np.minimum(1,np.arange(len(a),0,-1)/600)
    a=a/np.sqrt((a**2).mean())*.09
    n=int(g*GAP*sr);out.append(dict(i=i,t=round(t,3),d=round(len(a)/sr,3),x=x));tr+=[a,np.zeros(n)];t+=(len(a)+n)/sr
w=np.concatenate(tr);sf.write('vo/vo.wav',w/np.abs(w).max()*.9,sr);json.dump(dict(lines=out,total=len(w)/sr),open('vo/t.json','w'),ensure_ascii=False)
print([(o['i'],round(o['t'],1),round(o['d'],1)) for o in out],len(w)/sr)
