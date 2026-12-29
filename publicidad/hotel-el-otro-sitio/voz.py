# Uso: python3 voz.py <carpeta con kokoro.onnx y voices.bin> <carpeta de salida>
import sys,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
k=Kokoro(K+'/kokoro.onnx',K+'/voices.bin');V=k.get_voice_style
G=V('ef_dora')*.6+V('af_heart')*.4
A={'piscina':[("¿Este sitio te da miedo?",1.0,.15),("Mejor vámonos, ¡al otro sitio!",1.0,.45),("Hotel El Otro Sitio, en Chincha.",1.0,0)],
'karaoke':[("Había una voz, detrás de la puerta.",1.0,.35),("¡Era el karaoke!",1.0,.75),("Hotel El Otro Sitio, en Chincha.",1.0,0)],
'puerta':[("No todas las puertas dan miedo.",1.0,.15),("Piscina, comida, y karaoke.",1.0,.35),("Hotel El Otro Sitio, en Chincha.",1.0,0)]}
R={}
for n,L in A.items():
    t=.15;w=np.zeros(24000*7);R[n]=[]
    for x,s,g in L:
        a,sr=k.create(x,voice=G,speed=s/1.12,lang='es-419')
        a=np.interp(np.arange(0,len(a)-1,1.12),np.arange(len(a)),a)
        z=np.where(abs(a)>.012)[0];a=a[max(0,z[0]-400):z[-1]+1200];a=a*np.minimum(1,np.arange(len(a),0,-1)/600);a*=.09/np.sqrt((a**2).mean())
        i=int(t*sr);b=a[:len(w)-i];w[i:i+len(b)]+=b;R[n].append([round(t,2),round(t+len(a)/sr,2),x]);t+=len(a)/sr+g
    sf.write(f'{O}/{n}.wav',w,24000);print(n,R[n])
json.dump(R,open('tiempos.json','w'),ensure_ascii=False,indent=1)
