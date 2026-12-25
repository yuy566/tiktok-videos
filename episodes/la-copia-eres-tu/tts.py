import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
import numpy as np, soundfile as sf, json, glob
from kokoro_onnx import Kokoro
d=glob.glob('../../.cache/kokoro-js/package/voices')[0]
np.savez('../../.cache/voices.npz',**{n:np.fromfile(f'{d}/{n}.bin',dtype=np.float32).reshape(-1,1,256) for n in ['ef_dora','em_alex']})
k=Kokoro('../../.cache/kokoro.onnx','../../.cache/voices.npz')
# text, speed, gap after
L=[("Mamá pone tres gotas en mi leche, cada noche.",1.0,.25),
("Hoy, se la di a la planta.",1.0,.3),
("Me acosté y cerré los ojos.",.98,.35),
("A medianoche, mi mano empezó a arder.",1.0,.3),
("Había un mensaje.",1.0,.2),("No te duermas.",.88,.45),
("Era mi letra.",.95,.25),("Pero yo no lo escribí.",.95,.45),
("Entonces, escuché pasos.",.95,.7),
("Mamá entró, y me miró en silencio.",.95,.5),
("¿Ya se durmió?",.9,.15),("Preguntó una voz.",1.0,.35),
("Mamá respondió:",1.0,.15),("Sí. Ya puedes salir.",.9,.5),
("La puerta del armario se abrió.",.93,.6),
("Y salió una niña.",.95,.4),
("Tenía mi cara.",.95,.2),("Mi ropa.",.95,.2),("Mi estrella.",.95,.45),
("Mamá, ¿cuándo se va ella?",.95,.4),
("Mañana. Cuando ya no recuerde nada.",.92,.5),
("La niña levantó la mano.",.98,.2),("También tenía un mensaje.",.98,.3),
("No confíes en la que está en la cama.",.9,.6),
("Volví a mirar mi mano.",.95,.3),("Las letras habían cambiado.",.93,.6),
("La copia eres tú.",.82,1.0),
("¿Quién es la verdadera? Comenta uno o dos.",1.0,1.6)]
out=[];t=0.12;sr=24000;tr=[np.zeros(int(.12*sr))]
for i,(x,s,g) in enumerate(L):
    a,sr=k.create(x,voice='ef_dora',speed=s*.9,lang='es-419')
    nz=np.where(np.abs(a)>.012)[0]; a=a[max(0,nz[0]-600):nz[-1]+1500]
    a=a*np.minimum(1,np.arange(len(a),0,-1)/600)
    out.append(dict(i=i,t=round(t,3),d=round(len(a)/sr,3),x=x)); tr+=[a,np.zeros(int(g*1.15*sr))]; t+=len(a)/sr+int(g*1.15*sr)/sr
w=np.concatenate(tr); sf.write('vo/vo.wav',w/np.abs(w).max()*.9,sr)
json.dump(dict(lines=out,total=len(w)/sr),open('vo/t.json','w'),ensure_ascii=False)
for o in out: print(o)
print(len(w)/sr)
