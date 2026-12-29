# Voz con ElevenLabs. La clave la añade el proxy (secreto de red); aquí no se guarda.
# python3 voz_eleven.py voces            -> lista las voces de la cuenta
# python3 voz_eleven.py <voice_id> <carpeta de salida>
import sys,json,os,subprocess,urllib.request,numpy as np,soundfile as sf
B='https://api.elevenlabs.io/v1';H={'xi-api-key':os.environ.get('ELEVENLABS_API_KEY','proxy'),'Content-Type':'application/json'}
def api(p,d=None):return urllib.request.urlopen(urllib.request.Request(B+p,json.dumps(d).encode() if d else None,H),timeout=90).read()
if sys.argv[1]=='voces':
    for v in json.loads(api('/voices'))['voices']:print(v['voice_id'],v['name'],v.get('category'),v.get('labels'))
    sys.exit()
VID,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
A={'piscina':[("¿Este sitio te da miedo?",.12),("Mejor vámonos... ¡al otro sitio!",.4),("Hotel El Otro Sitio, en Chincha.",0)],
'karaoke':[("Había una voz... detrás de la puerta.",.2),("¡Era el karaoke!",.4),("Hotel El Otro Sitio, en Chincha.",0)],
'puerta':[("No todas las puertas dan miedo.",.12),("Piscina, comida... ¡y karaoke!",.35),("Hotel El Otro Sitio, en Chincha.",0)]}
R={}
for n,L in A.items():
    t=.15;w=np.zeros(24000*7);R[n]=[]
    for i,(x,g) in enumerate(L):
        m=f'{O}/{n}{i}.mp3'
        if not os.path.exists(m) or not os.path.getsize(m):
            r=api(f'/text-to-speech/{VID}?output_format=mp3_44100_128',dict(text=x,model_id='eleven_multilingual_v2',voice_settings=dict(stability=.4,similarity_boost=.8,style=.35,use_speaker_boost=True)))
            open(m,'wb').write(r)
        subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-ac','1','-ar','24000',m[:-3]+'wav'],check=True);a,sr=sf.read(m[:-3]+'wav')
        z=np.where(abs(a)>.012)[0];a=a[max(0,z[0]-400):z[-1]+1200];a=a*np.minimum(1,np.arange(len(a),0,-1)/600);a*=.09/np.sqrt((a**2).mean())
        k=int(t*sr);b=a[:len(w)-k];w[k:k+len(b)]+=b;R[n].append([round(t,2),round(t+len(a)/sr,2),x]);t+=len(a)/sr+g
    sf.write(f'{O}/{n}.wav',w,24000);print(n,R[n],'SE PASA DE 6,8 s' if R[n][-1][1]>6.8 else'')
json.dump(R,open('tiempos.json','w'),ensure_ascii=False,indent=1)
