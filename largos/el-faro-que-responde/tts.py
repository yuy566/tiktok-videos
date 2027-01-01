import json,subprocess,base64,sys,os
from concurrent.futures import ThreadPoolExecutor
from guion import G
V='docnJuK8quOBUXe3sDlt'  # Nestor - Energetic & Funny Storyteller
def go(i):
    n,L=G[i];f=f'vo/{n}.json'
    if os.path.exists(f):return n,'ya'
    body=dict(text='\n\n'.join(x for x,_ in L),model_id='eleven_v4',language_code='es',seed=7,voice_settings=dict(stability=.45,similarity_boost=.8,use_speaker_boost=True,speed=.97))
    r=subprocess.run(['curl','-sS','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(body)],capture_output=True,text=True)
    d=json.loads(r.stdout)
    if 'audio_base64' not in d:return n,r.stdout[:400]
    open(f'vo/{n}.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(f,'w'));return n,d['alignment']['character_end_times_seconds'][-1]
ids=range(len(G)) if len(sys.argv)<2 else [int(a) for a in sys.argv[1:]]
with ThreadPoolExecutor(2) as p:
    for r in p.map(go,ids):print(*r,flush=True)
