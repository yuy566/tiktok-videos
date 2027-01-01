# portada, subtitulos y descripcion
from planos import *
R='/home/user/tiktok-videos/videos/'
s=S.Surface(W,H);c=s.getCanvas()
c.save();c.translate(0,-60);c.scale(1.02,1.1);mar(c,3.35,'noche',(1080,790,.44),hz=640,ang=.35);punto(c,1560,634,1,'#ffd98a',2.4);c.restore()
c.drawRect(S.Rect.MakeLTRB(0,0,W,H),LG(0,0,900,0,[('#02040c',.55),('#02040c',0)]))
persona(c,470,600,3.0,'nora',2,'noche',legs=False,lx=.75,ly=-.05,op=1.2,brow=-1.3,bo='o',lit=.95,rim='#ffd27a')
c.drawOval(S.Rect.MakeLTRB(1430,500,1755,770),K('#ff3b30',16))
for q,k in((lambda:K('#05060f',44),0),(lambda:F('#ffe14a'),1)):
    for t,y,z in(('AHÍ NO',212,180),('HAY NADA',385,180)):
        f=font('sans',z);b=S.TextBlob(t,f);x=1830-f.measureText(t);c.drawTextBlob(b,x,y,q())
s.makeImageSnapshot().save(R+'el-faro-que-responde-portada.jpg',S.kJPEG,90)
# subtitulos
SPOK={'hache':'H','o':'O','ele':'L','a':'A','ene':'N','erre':'R','pe':'P'}
def ts(t):t=max(0,t);return f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t%1*1000):03d}'
out=[];n=0
for o in D['L']:
    w=o['w']
    if re_ := all(x[0].strip('.,').lower() in SPOK for x in w[-4:]) and len(w)<=6:w=[(SPOK.get(x[0].strip('.,').lower(),x[0])+('.' if x[0].strip('.,').lower() in SPOK else '') if i>=len(w)-4 else x[0],x[1],x[2]) for i,x in enumerate(w)]
    g=[];cur=[]
    for x in w:
        L=len(' '.join(y[0] for y in cur+[x]))
        if cur and (L>78 or (L>38 and cur[-1][0][-1] in '.?!:')):g.append(cur);cur=[]
        cur.append(x)
    g.append(cur)
    for q in g:
        s_=' '.join(y[0] for y in q)
        if len(s_)>42:
            i=min((abs(m-len(s_)/2),m) for m in range(len(s_)) if s_[m]==' ')[1];s_=s_[:i]+'\n'+s_[i+1:]
        out.append([q[0][1]-.05,q[-1][2]+.25,s_])
for a,b in zip(out,out[1:]):a[1]=min(a[1],b[0]-.02)
out=[f'{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n' for i,(a,b,x) in enumerate(out)]
open(R+'el-faro-que-responde.srt','w').write('\n'.join(out))
m=lambda t:f'{int(t//60)}:{int(t%60):02d}'
cap=[(0,'La mano en el interruptor'),(at('lunes',0),'Isla Última'),(at('hola',0),'Alguien contesta'),(at('martes',0),'La taza azul'),(at('miercoles',0),'El bote vacío'),(at('jueves',0),'El secreto del abuelo'),(at('viernes',0),'Diez segundos'),(at('climax',0),'Oscuridad total'),(at('amanecer',0),'El Santa Lucía'),(at('treinta',0),'Treinta años después')]
open(R+'el-faro-que-responde.txt','w').write(f"""TÍTULO
Una luz en medio del mar le contestó… y ahí no hay nada

DESCRIPCIÓN
Nora vive en un faro con su abuelo y tres reglas. La más rara: jamás hagas señales hacia el norte. Una noche, ella la rompe. Y la oscuridad le contesta por su nombre.

Hay una luz escondida en esta historia. Aparece tres veces antes del final. ¿En qué minuto la viste?

"""+'\n'.join(f'{m(t)} {x}' for t,x in cap)+"""

Historia original de ficción, con personajes inventados. Animación propia; narración con voz sintética.

#historiasanimadas #misterio #cuentosanimados

COMENTARIO PARA FIJAR
Tres veces. La luz del sur aparece TRES veces antes del final 👀 ¿En qué minutos? El primero que acierte los tres queda fijado aquí.
""")
print('luz del sur:',[(m(TS[i]),m(TS[i+1])) for i in(16,75,157)])
