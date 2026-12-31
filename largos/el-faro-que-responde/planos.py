import json,bisect
from arte import *
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vo/t.json')));TOT=D['total'];LN={(o['act'],o['k']):o for o in D['L']}
def at(a,k,w=None,n=0):
    o=LN[a,k]
    if w is None:return o['t']-.12
    if not isinstance(w,str):return o['t']+w
    h=[q for q in o['w'] if w.lower() in q[0].lower()]
    if not h:raise KeyError((a,k,w))
    return h[n][1]
def fin(a,k):o=LN[a,k];return o['t']+o['d']
MC=dict(A='.-',B='-...',C='-.-.',D='-..',E='.',F='..-.',G='--.',H='....',I='..',J='.---',L='.-..',M='--',N='-.',O='---',P='.--.',Q='--.-',R='.-.',S='...',T='-',U='..-',V='...-',Z='--..')
MO=[] # (quien,t0,t1)
def mletra(q,ch,t,u):
    for s in MC[ch]:
        d=u*(3 if s=='-' else 1);MO.append((q,t,t+d));t+=d+u
    return t
def mfrase(q,s,t,u,tmax=1e9,pausa=True):
    for ch in s:
        if ch==' ':t+=4*u;continue
        if t>tmax:break
        t=mletra(q,ch,t,u)+(2*u+(5*u if ch=='O' and pausa else 0))
    return t
def on(q,T):
    v=0
    for w,a,b in MO:
        if w==q and a-.03<T<b+.12:v=max(v,cl((T-a+.03)/.04) if T<b else math.exp(-(T-b)*26))
    return v
def deletreo(q,a,k,ws,s,u=.075):
    L=[]
    for w,ch in zip(ws,s):t=at(a,k,w[0],w[1]) if isinstance(w,tuple) else at(a,k,w);mletra(q,ch,t,u);L.append((ch,t))
    return L
HOLA=['Hache','O.','Ele','A.'];NORA=['Ene','O.','Erre','A.']
h1=deletreo('N','hola',2,HOLA,'HOLA');mfrase('L','HOLA',fin('hola',4)-.25,.075);mfrase('L','HOLA',at('hola',5)+2.2,.07,at('hola',6)-.4)
h2=deletreo('L','hola',6,['hache','o,','ele','a.'],'HOLA');h3=deletreo('L','hola',9,NORA,'NORA')
mfrase('L','NO TOQUES LA TAZA AZUL',at('martes',1,'luz'),.055,at('martes',3))
mfrase('N','QUIEN ERES',at('miercoles',0,'Nora'),.055,fin('miercoles',0)+.6);mfrase('L','MANANA LLEGA UN BOTE VACIO',at('miercoles',1,'cuando'),.055,at('miercoles',3)-.2)
mfrase('L','NO APAGUES EL FARO',at('jueves',3,'luz'),.055,at('jueves',4));mfrase('L','HOLA NORA HOLA',at('jueves',10,'Y'),.09,fin('jueves',10)+.4)
mfrase('N','DONDE ESTA MI PAPA',at('viernes',1,'preg'),.05,fin('viernes',1)+.5);mfrase('L','NO APAGUES EL FARO NO APAGUES EL FARO NO APAGUES EL FARO',at('viernes',2,'luz'),.045,fin('viernes',3)-.3)
mfrase('L','LA LUZ NO MIENTE',at('climax',0),.06,at('climax',1)-.3)
p1=deletreo('N','climax',7,['Pe.','A.',('Pe.',1),('A.',1)],'PAPA',.07);mfrase('N','PAPA PAPA PAPA PAPA',at('climax',8),.05,at('climax',9)-.1)
n1=deletreo('B','climax',12,NORA,'NORA',.08)
h4=deletreo('L','treinta',3,HOLA,'HOLA',.085);mfrase('N','HOLA NORA',at('treinta',6,'Hola'),.06);mfrase('N','NO NO NO APAGUES EL FARO',at('treinta',7,'¡No'),.06,fin('treinta',7)+.3);mfrase('N','NO APAGUES EL FARO',at('treinta',8),.06,at('treinta',9)-.3)
mfrase('S','AHORA MIRA AL SUR',fin('treinta',10)-.2,.065,at('treinta',11,'Pero')+2,False);mfrase('S','AHORA MIRA AL SUR',at('treinta',12),.05,at('treinta',13)-.2,False)
RAY=[at('frio',0)+.1,at('frio',2,'tormenta'),at('frio',4,'grita'),at('frio',5)+.9,at('viernes',0)+.15,at('viernes',4)-.5,at('viernes',6,'golpeaba'),at('viernes',8)-.3,at('viernes',13)+.02,at('viernes',14)+.02,at('climax',2,'apagó'),at('climax',3)+.05,at('climax',4)+2.6,fin('climax',9)+.2]
sur3=lambda T:.35+.65*(math.sin(T*2.6)>-.2)
# ---------- rotulos
def letras(c,T,L,y=900,col='#ffd27a',sz=150):
    n=len(L);w=190
    for i,(ch,t) in enumerate(L):
        x=960+(i-(n-1)/2)*w
        if T<t:c.drawLine(x-50,y+22,x+50,y+22,K('#ffffff',5,.22));continue
        k=bk((T-t)/.28);c.save();c.translate(x,y-40);c.scale(k,k);tx(c,ch,0,52,sz,F(col,.55,16),'mono');tx(c,ch,0,52,sz,F('#fff7e0'),'mono');c.restore()
        s=MC[ch];ww=sum(34 if q=='-' else 12 for q in s)+10*(len(s)-1);xx=x-ww/2
        for q in s:l=34 if q=='-' else 12;rr(c,xx,y+44,l,12,6,F(col));xx+=l+10
def frase(c,T,W_,y=930,sz=92,col='#ffd27a',niebla=False,NO=None):
    if not W_:return
    f=font('mono',sz);s=' '.join(w for w,_ in W_);tw=f.measureText(s);x=960-tw/2;sp=f.measureText(' ')
    c.drawRect(S.Rect.MakeLTRB(-100,y-190,2100,1300),LG(0,y-190,0,y-40,[('#02040c',0),('#02040c',.62)]))
    if niebla and T>W_[0][1]-.4:
        a=cl((T-W_[0][1]+.4)/.5);el(c,x-110,y-30,95,44,F('#a9bdd4',.42*a,26));el(c,x-80+8*math.sin(T),y-24,60,26,F('#cfdcec',.28*a,18))
    for w,t in W_:
        ww=f.measureText(w)
        if T>=t:a=cl((T-t)/.18);c.drawString(w,x,y+(1-ss(a))*18,f,F(col,.55*a,15));c.drawString(w,x,y+(1-ss(a))*18,f,F('#fff7e0',a))
        x+=ww+sp
def wd(a,k,ws):return [(w.upper(),at(a,k,q,n)) for w,q,n in ws]
def rotulo(c,s,x,y,sz,a,col='#fff4dc',f='sans',sp=0,al=.5,glo='#000010'):
    if a>0:tx(c,s,x+3,y+5,sz,F(glo,.6*a,8),f,al,sp);tx(c,s,x,y,sz,F(col,a),f,al,sp)
# ---------- fondos
BG={'cup':lambda m,o:(lambda k:cupula(k,3,m,o)),'coc':lambda m,o:(lambda k:cocina(k,3,m)),'pla':lambda m,o:(lambda k:playa(k,3,m)),'mue':lambda m,o:(lambda k:muelle(k,3,m)),'co0':lambda m,o:(lambda k:cocina(k,3,m,0)),'mar':lambda m,o:(lambda k:mar(k,3,m,None))}
def ev(p,u,t):return {a:(v(u,t) if callable(v) and a not in('hold','holdl') else v) for a,v in p.items()}
def cer(k,bg,m='noche',x=960,y=520,s=2.35,o=1,extra=None,L=.55,ray=0,**p):
    def f(c,u,t,T):
        fondo(c,(bg,m,o),BG[bg](m,o),T);r=rayo(T,RAY) if m=='tormenta' else 0
        if m=='tormenta' and bg!='coc':
            c.drawPaint(F('#cfe0ff',r*.35,add=True))
        persona(c,x,y,s,k,T,m,legs=False,lit=max(L,r),**ev(p,u,t))
        if extra:extra(c,u,t,T)
    return f
def cup(m='noche',o=1,ps=(),bt=None,extra=None,q='L',puerta=1,fogk=1,nx=1180,ov=None):
    def f(c,u,t,T):
        oo=o(u,t,T) if callable(o) else o;r=rayo(T,RAY) if m=='tormenta' else 0
        cupula(c,T,m,oo,norte=on(q,T) if q else 0,ray=r,bt=bt(u,t,T) if bt else None,puerta=puerta,nx=nx,fogk=fogk)
        if ov:ov(c,u,t,T)
        for a in ps:
            a=dict(a);k=a.pop('k');x,y,s=a.pop('x'),a.pop('y'),a.pop('s');n=a.pop('sen',0);v=ev(a,u,t)
            if n:v['hold']=linterna(on('N',T),n)
            persona(c,x(u,t) if callable(x) else x,y,s,k,T,m,lit=max(.25*oo,r*.8),**v)
        if extra:extra(c,u,t,T)
    return f
def coc(m='noche',ps=(),cu=1,extra=None,luz=1,mesa_=None):
    def f(c,u,t,T):
        cocina(c,T,m,cu,luz=luz,mesa=False)
        for a in ps:
            a=dict(a);k=a.pop('k');x,y,s=a.pop('x'),a.pop('y'),a.pop('s');persona(c,x,y,s,k,T,m,lit=.8,**ev(a,u,t))
        rr(c,300,800,1320,46,10,LG(0,800,0,846,['#c08e5e','#7a5236']));c.drawRect(S.Rect.MakeLTRB(360,846,416,1200),F('#5e3e2c'));c.drawRect(S.Rect.MakeLTRB(1504,846,1560,1200),F('#5e3e2c'))
        if mesa_:mesa_(c,u,t,T)
        if extra:extra(c,u,t,T)
    return f
def ext(m,extra=None,q=None,ondas=None,**o):
    def f(c,u,t,T):
        k={a:(v(u,t,T) if callable(v) else v) for a,v in o.items()}
        if q:k['norte']=on(q,T)
        if m=='tormenta':k.setdefault('ray',rayo(T,RAY))
        mar(c,T,m,**k)
        if extra:extra(c,u,t,T)
    return f
def interruptor(cuenta=None,dedo=lambda u,t:0,m='tormenta'):
    def f(c,u,t,T):
        fondo(c,('cup',m,1),BG['cup'](m,1),T,dim=.35);r=rayo(T,RAY);c.drawPaint(F('#cfe0ff',r*.25,add=True))
        rr(c,560,150,560,800,26,LG(560,150,1120,950,['#6e7c92','#2e3850']));c.drawRoundRect(S.Rect.MakeXYWH(560,150,560,800),26,26,K('#9fb0c8',5,.6))
        for x,y in((600,190),(1080,190),(600,910),(1080,910)):c.drawCircle(x,y,14,F('#a8b4c6'));c.drawLine(x-8,y-6,x+8,y+6,K('#3a4458',4))
        rr(c,690,210,300,74,8,F('#14192a'));tx(c,'FARO',840,264,50,F('#ffcf6a'),'mono',sp=8)
        rr(c,790,380,100,430,40,F('#141a2a'));c.drawCircle(690,440,17,F('#6dff9a'));glow(c,690,440,80,'#6dff9a',.7);tx(c,'ON',690,510,34,F('#dfe8f4'),'med');c.drawCircle(690,740,17,F('#5a2424'));tx(c,'OFF',690,810,34,F('#dfe8f4'),'med')
        d=dedo(u,t);y=440+d*300;rr(c,816,min(y,595),48,abs(595-y)+30,14,LG(816,0,864,0,['#c8d2e0','#6a768c']));rr(c,730,y-42,220,84,34,LG(0,y-42,0,y+42,['#ff6a55','#a8261e']));rr(c,752,y-32,176,18,9,F('#ffffff',.3))
        sh=math.sin(T*37)*2.5;q=KD['nora'];X,Y=930+sh,y-26
        a=P();a.moveTo(1960,1060);a.quadTo(1500,900,X+190,Y+90);c.drawPath(a,K(q['cd'],190));c.drawPath(a,K(q['cl'],172));c.drawLine(X+190,Y+92,X+150,Y+70,K(q['cd'],180,.9))
        c.drawLine(X+130,Y+66,X+60,Y+30,K('#e2ae8c',112));
        for i in range(4):c.drawLine(X+70+i*4,Y-30+i*34,X-90+i*16,Y-34+i*31,K(q['sh'],42));c.drawLine(X+70+i*4,Y-32+i*34,X-88+i*16,Y-37+i*31,K('#eec09c',35))
        c.drawLine(X+90,Y+60,X-6,Y+118,K('#eec09c',40))
        if cuenta:
            n=cuenta(T)
            if n:s,t0=n;k=bk((T-t0)/.25);c.save();c.translate(330,560);c.scale(k,k);tx(c,s,0,120,340,F('#ff5a45',.5,30),'mono');tx(c,s,0,120,340,F('#fff0e4'),'mono');c.restore()
    return f
def cuaderno(lines,rot=-3,m='noche',pluma=None,z=1.0,dim=.35,seg=None):
    def f(c,u,t,T):
        fondo(c,('cup',m,1),BG['cup'](m,1),T,dim=dim);papel(c,960,560,1240,960,rot,lines(T),sz=130)
        if pluma:
            x,y=pluma(T);persona_mano(c,x,y,T)
        if seg:seg(c,u,t,T)
    return f
def persona_mano(c,x,y,T):
    q=KD['nora'];x+=6*math.sin(T*17);y+=5*math.sin(T*23);a=P();a.moveTo(2000,1300);a.quadTo(x+420,y+330,x+170,y+170);c.drawPath(a,K(q['cd'],150));c.drawPath(a,K(q['cl'],134));c.drawLine(x,y,x+120,y-150,K('#f0b429',18));c.drawLine(x,y,x+8,y-10,K('#2a2024',12))
    el(c,x+110,y+90,82,74,F('#eec09c'))
    for i in range(3):c.drawLine(x+80,y+50+i*34,x+30+i*12,y+6+i*34,K(q['sh'],40));c.drawLine(x+80,y+48+i*34,x+32+i*12,y+4+i*34,K('#eec09c',34))
def morsecard(L,q='L',m='noche',fogk=1,nx=960,**kw):
    def f(c,u,t,T):mar(c,T,m,None,norte=on(q,T),hz=560,nx=nx,ns=2.1,fogk=fogk);c.drawRect(S.Rect.MakeLTRB(-100,700,2100,1300),LG(0,700,0,860,[('#02040c',0),('#02040c',.55)]));letras(c,T,L,**kw)
    return f
def mensaje(W_,q='L',m='noche',niebla=False,col='#ffd27a',fogk=1):
    def f(c,u,t,T):
        r=rayo(T,RAY) if m=='tormenta' else 0
        mar(c,T,m,None,norte=on(q,T),hz=560,nx=960,ns=2.1,fogk=fogk,ray=r)
        if niebla:fog(c,T,280,560,.6,'#a9bdd4',60,1.1,200)
        frase(c,T,W_,niebla=niebla,col=col)
    return f
def nada(col='#02030a'):return lambda c,u,t,T:c.drawPaint(F(col))
def reglas(i):
    R=['1  El faro NUNCA se apaga de noche','2  Con niebla, nadie sale al mar','3  JAMÁS hagas señales al norte']
    def f(c,u,t,T):
        fondo(c,('coc','noche',1),BG['coc']('noche',1),T,dim=.25)
        papel(c,960,540,1300,860,1.5,[(R[j],-560,-170+j*200,1 if j<i else cl(t/1.6),'#b03028' if j==2 else '#2a2a4a',74) for j in range(i+1)],rayas=False)
        c.drawCircle(960,150,22,F('#c8433f'));c.drawCircle(953,143,7,F('#ffb0a0'))
        if i==0:mini(c,1420,760,t)
    return f
def mini(c,x,y,t):pass
PL=[]
def pl(t,fn,z=(1.0,1.06),f=(960,540),sh=0,tr=0):PL.append((t,fn,z,f,sh,tr))
apag=lambda T:0 if T>at('climax',2,'apagó') else 1
# ===== FRIO
# acto frio
pl(0,cer('nora','cup','tormenta',lx=-.5,op=1.2,brow=-1.1,bo='g',wind=.3,shake=1,y=500,s=2.5),z=(1.0,1.12),sh=.5)
pl(at('frio',0,'mano'),interruptor(),z=(1.02,1.1),f=(840,440))
pl(at('frio',1,'único'),ext('tormenta',isla=(620,700,.72)),z=(1.15,1.0),f=(620,300),sh=.4)
pl(at('frio',2),ext('tormenta',isla=(330,820,1.0),amp=1.2),z=(1,1.08),sh=.6)
pl(at('frio',2,'hay',1),ext('tormenta',isla=None,amp=1.3,bt=lambda u,t,T:dict(x=1050,s=.34,i=4,rojo=.5+.5*math.sin(T*5))),z=(1.0,1.35),f=(1060,640),sh=.5)
pl(at('frio',3),cup('tormenta',1,[dict(k='nora',x=880,y=400,s=.72,back=True,wind=.2)]),z=(1,1.12),f=(1100,480))
pl(at('frio',3,'nunca'),mensaje([],'L','tormenta'),z=(1.0,1.2),f=(960,540))
pl(at('frio',4),cup('tormenta',1,[dict(k='nora',x=1180,y=420,s=.72,lx=.9,op=1.2,brow=-1,bo='o')]),z=(1.05,1.12),f=(1500,520),sh=.7)
pl(at('frio',4,'grita'),cer('abuelo','coc','tormenta',brow=1,bo='h',op=1.15,ly=-.1,la=lambda u,t:((-190,260),(-150,60+20*math.sin(t*14))),lg=1,L=.5,s=2.0,y=470),z=(1,1.08),sh=1)
pl(at('frio',4,'última'),cer('abuelo','coc','tormenta',brow=-1.2,bo='h',op=1.0,s=2.7,y=520,lx=-.2,L=.5),z=(1,1.06))
pl(at('frio',5),interruptor(lambda T:('10',at('frio',5)+.2)),z=(1.0,1.1),f=(800,480),sh=.6)
pl(at('frio',6),ext('tormenta',isla=(960,760,.95),ang=lambda u,t,T:-t*(2+u*9)),z=(1.0,1.25),f=(960,240))
pl(at('frio',6,'volver'),ext('noche',isla=(960,760,.95),ang=lambda u,t,T:-t*5*(1-u)),z=(1.25,1.0),f=(960,240))
pl(at('frio',7),cer('nora','mar','noche',lx=lambda u,t:-.6+1.2*u,bo='s',x=660),z=(1,1.05))
pl(at('frio',7,'Hay'),ext('noche',isla=None),z=(1.0,1.18),f=(960,640))
def titulo(c,u,t,T):
    a=ss((t-.35)/.9);rotulo(c,'EL FARO',1270,440,170,a,'#fff4dc',sp=6);rotulo(c,'QUE RESPONDE',1270,590,112,ss((t-.8)/.9),'#ffcf6a',sp=6)
    w=330*ss((t-1.2)/1);c.drawLine(1270-w,650,1270+w,650,K('#c8433f',7))
pl(fin('frio',7)+.35,ext('noche',extra=titulo,isla=(470,840,1.02)),z=(1,1.05))
# ===== LUNES
# acto lunes
pl(at('lunes',0),ext('noche',isla=(620,700,.72),sur=lambda u,t,T:sur3(T)),z=(1.0,1.05),tr=.5)
pl(at('lunes',1),coc('tarde',[dict(k='nora',x=760,y=410,s=.8,bo='h',lx=.5,op=1.1,la=lambda u,t:((-190,240),(-200+30*math.sin(t*7),120)),ra=lambda u,t:((190,240),(210+30*math.sin(t*6),130))),dict(k='abuelo',x=1160,y=380,s=.86,lx=-.3,op=.7)]),z=(1,1.08))
pl(at('lunes',1,'Elías'),cer('abuelo','coc','tarde',lx=-.6,op=.6,L=.9),z=(1.02,1.1))
pl(at('lunes',2),ext('tarde',isla=(900,790,.95),on=lambda u,t,T:ss(t-1.2)),z=(1.2,1.05),f=(900,260))
pl(at('lunes',2,'apagarla'),ext('alba',isla=(900,790,.95),on=lambda u,t,T:1-ss(t-.5)),z=(1.05,1.12),f=(900,260))
for i in range(3):pl(at('lunes',3+i),reglas(i),z=(1,1.05))
pl(at('lunes',5,'jamás'),ext('noche',isla=None),z=(1,1.25),f=(960,560))
pl(at('lunes',6),cup('noche',1,[dict(k='nora',x=860,y=420,s=.74,lx=.7,bo='h',op=1.1,ly=-.3),dict(k='abuelo',x=1200,y=370,s=.8,back=True)],q=None),z=(1,1.07))
pl(at('lunes',6,'Nada'),cer('abuelo','cup','noche',lx=.8,op=.75,bo='h',brow=-.4,L=.7),z=(1,1.08))
pl(at('lunes',7),cer('abuelo','cup','noche',lx=1,ly=.5,op=.5,brow=-1,L=.7,x=1100),z=(1.08,1.14))
pl(at('lunes',8),lambda c,u,t,T:(fondo(c,('coc','noche',1),BG['coc']('noche',1),T,dim=.2),foto_(c,960,540,1.75)),z=(1.0,1.12))
pl(at('lunes',9),ext('tarde',isla=(420,760,.8),bt=lambda u,t,T:dict(x=1000+t*70,s=.55-.04*t,i=6,rojo=.3)),z=(1,1.06),f=(1200,600))
pl(at('lunes',9,'Esa'),ext('recuerdo',isla=(300,740,.7),fogk=1.2,bt=lambda u,t,T:dict(x=1250+t*40,s=.28,i=3,luz=1-u*.6)),z=(1,1.1),f=(1300,600))
pl(at('lunes',9,'nunca'),ext('recuerdo',isla=None,fogk=1.6),z=(1.0,1.12))
pl(at('lunes',10),coc('noche',[]),z=(1.35,1.9),f=(470,350))
pl(at('lunes',11),cer('martin','coc','noche',x=760,lx=.5,bo='S',L=.9,ra=lambda u,t:((170,230),(170,90)),hold=linterna(.9,20,.8),s=1.7,y=440,extra=lambda c,u,t,T:persona(c,1330,640,1.5,'nora',T,'noche',lx=-.6,ly=-.3,bo='S',op=1.15,legs=False,lit=.9)),z=(1,1.07))
def ventanas(c,u,t,T):
    a,b=(math.sin(t*9)>0)*1,(math.sin(t*7+1)>.2)*1
    for x,o in((330,a),(1590,b)):
        c.drawRect(S.Rect.MakeXYWH(x-170,230,340,440),F('#3a2f3a'));glow(c,x,450,420,'#ffd98a',.7*o);c.save();c.clipRect(S.Rect.MakeXYWH(x-170,230,340,440))
        persona(c,x,480,.85,'martin' if x<900 else 'nora',T,'noche',legs=False,bo='S',lx=.7 if x<900 else -.7,lit=.4+.5*o,ra=((130,230),(120 if x<900 else -20,130)),hold=linterna(o,70 if x<900 else -70,.8));c.restore()
        c.drawRect(S.Rect.MakeXYWH(x-170,230,340,440),K('#8a6448',26))
    for i,s in enumerate('.... --- .-.. .-'.split()):
        x=960+(i-1.5)*190;y=460+18*math.sin(t*3+i);X=x-60
        for q in s:l=36 if q=='-' else 13;rr(c,X,y,l,13,6,F('#ffd27a',ss(t*2-i*.3)));X+=l+10
def casa_n(c,u,t,T):
    c.drawPaint(LG(0,0,0,1080,['#5a5e78','#34384f']));[c.drawLine(-60,40+i*62,2000,40+i*62,K('#2a2d42',5,.7)) for i in range(18)];ventanas(c,u,t,T)
pl(at('lunes',11,'Puntos'),casa_n,z=(1,1.04))
pl(at('lunes',12),cup('noche',1,[dict(k='nora',x=960,y=440,s=.72,back=True)],q=None),z=(1.12,1.0))
pl(at('lunes',12,'Nora'),cer('nora','cup','noche',lx=.4,ly=.6,op=.7,brow=-1,bo='t',L=.7),z=(1,1.08))
# ===== HOLA
# acto hola
pl(at('hola',0),ext('noche',isla=(1200,860,1.15)),z=(1.0,1.12),f=(1200,220),tr=.6)
pl(at('hola',1),cer('nora','coc','noche',op=1.05,lx=lambda u,t:math.sin(t*2)*.6,L=.5),z=(1,1.05))
pl(at('hola',1,'Subió'),cup('noche',1,[dict(k='nora',x=lambda u,t:1560-420*ss(u*1.2),y=430,s=.72,lx=-.7,ra=((130,270),(80,300)),sen=20)],q=None),z=(1.05,1.1))
pl(at('hola',1,'rompió'),cer('nora','cup','noche',lx=.3,op=.9,brow=.5,bo='s',ra=((190,240),(120,150)),hold=linterna(0,-10,.8),L=.75),z=(1,1.1))
def nsen(L,**k):
    return cup('noche',1,[dict(k=k.get('k','nora'),x=960,y=440,s=.74,back=True,ra=((150,230),(150,130)),sen=18)],q=None,extra=lambda c,u,t,T:(c.drawRect(S.Rect.MakeLTRB(-100,740,2100,1300),LG(0,740,0,900,[('#02040c',0),('#02040c',.75)])),letras(c,T,L,y=930)))
pl(at('hola',2),nsen(h1),z=(1,1.06))
pl(at('hola',3),ext('noche',isla=None,hz=560),z=(1,1.14),f=(960,560))
pl(at('hola',4),cer('nora','cup','noche',bo='S',op=.85,lx=lambda u,t:-.3+.2*math.sin(t*3),L=.75),z=(1,1.04))
pl(at('hola',4,'dio'),cup('noche',1,[dict(k='nora',x=lambda u,t:980+60*t,y=440,s=.74,lx=.9,bo='n')],nx=780),z=(1,1.05))
pl(at('hola',4,'cristal'),cer('nora','cup','noche',bo='o',op=1.2,lx=lambda u,t:.9-1.6*ss(t*1.1-.7),brow=-1,L=.6,extra=lambda c,u,t,T:c.drawPaint(F('#ffe1a0',.22*on('L',T),add=True))),z=(1.0,1.14))
pl(at('hola',5),cup('noche',1,[dict(k='nora',x=760,y=440,s=.74,back=True)]),z=(1,1.12),f=(1180,540))
pl(at('hola',5,'luz'),lambda c,u,t,T:mar(c,T,'noche',None,norte=on('L',T),hz=560,nx=960,ns=2.1),z=(1.0,1.2),f=(960,555))
def cl_(T,L,x0,y0):return [(ch,x0+i*150,y0,1 if T>t else 0,'#2a2a4a',150) for i,(ch,t) in enumerate(L)]
pl(at('hola',6),cuaderno(lambda T:cl_(T,h2,-380,-120),pluma=lambda T:(620+150*sum(T>t+.1 for _,t in h2),500)),z=(1,1.06))
pl(at('hola',7),cer('nora','cup','noche',bo='s',lx=-.4,op=.9,brow=.4,L=.7),z=(1,1.06))
pl(at('hola',8),cup('noche',1,[dict(k='nora',x=760,y=440,s=.74,back=True)]),z=(1.1,1.2),f=(1180,540))
pl(at('hola',9),morsecard(h3),z=(1,1.08),f=(960,560))
pl(at('hola',10),cuaderno(lambda T:[('HOLA',-380,-120,1,'#2a2a4a',150),('NORA',-380,90,1,'#b03028',170)],rot=-5),z=(1.05,1.12))
pl(fin('hola',10)+.45,cer('nora','cup','noche',bo='o',op=1.25,brow=-1.2,lx=-.3,L=.6,s=2.6),z=(1.0,1.15))
# ===== MARTES
# acto martes
pl(at('martes',0),coc('dia',[dict(k='nora',x=700,y=410,s=.8,lx=.8,op=1.0,brow=-.6),dict(k='abuelo',x=1180,y=380,s=.86,back=True)]),z=(1,1.06),tr=.5)
pl(at('martes',0,'¿Tú'),cer('nora','coc','dia',L=1,brow=.6,bo='h',lx=0),z=(1.04,1.1))
pl(at('martes',1),ext('niebla',isla=(560,740,.8),q='L'),z=(1.02,1.1),f=(1100,560))
pl(at('martes',1,'como'),cup('niebla',1,[dict(k='nora',x=780,y=440,s=.74,back=True)]),z=(1.05,1.15),f=(1150,540))
pl(at('martes',2),mensaje(wd('martes',2,[('toques','Toques',0),('la','la',0),('taza','taza',0),('azul','azul',0)]),m='niebla',niebla=True),z=(1,1.04))
ZT=[('Toques la taza azul',-480,-150,1,'#2a2a4a',118)]
pl(at('martes',3),cuaderno(lambda T:ZT+[('¿?',220,60,cl(T-at('martes',3)-1),'#b03028',190)],m='niebla'),z=(1,1.07))
pl(at('martes',3,'Nadie'),cer('nora','cup','niebla',brow=.8,lx=.5,ly=-.4,bo='n',tilt=4,L=.65),z=(1,1.05))
pl(at('martes',4),ext('alba',isla=(900,790,.9),on=0),z=(1,1.06))
pl(at('martes',4,'Abrió'),coc('dia',[dict(k='nora',x=760,y=410,s=.8,lx=-.8,ly=-.2,op=1.1,la=lambda u,t:((-190,170),(lp(-150,-245,ss(u*1.3)),lp(300,20,ss(u*1.3)))))]),z=(1.1,1.35),f=(560,400))
def tz(c,u,t,T):
    fondo(c,('coc','dia',1),BG['coc']('dia',1),T,dim=.1);c.drawRect(S.Rect.MakeLTRB(-60,800,2000,880),LG(0,800,0,880,['#c08e5e','#6e4a32']));c.drawRect(S.Rect.MakeLTRB(-60,880,2000,1200),F('#1c1620',.7))
    k=T-at('martes',5,'rozó')-.15
    x=960+(8*math.sin(T*60) if 0<k<.18 else 0)+max(0,k-.18)*160
    c.save();c.translate(x,700);c.rotate(max(0,k-.18)*46);taza(c,0,0,2.4,t=T);c.restore();X=640+130*ss(t*1.2)
    a=P();a.moveTo(-150,1120);a.quadTo(200,760,X-90,600);c.drawPath(a,K('#a93c30',130));c.drawPath(a,K('#d9583c',114));mano(c,X-40,590,78,KD['nora']['sk'],KD['nora']['sh'],0,2.4)
pl(at('martes',5),tz,z=(1.05,1.12))
def rompe(c,u,t,T):
    fondo(c,('co0','dia',1),BG['co0']('dia',1),T,dim=.2);c.drawRect(S.Rect.MakeLTRB(-60,790,2000,1200),LG(0,790,0,1100,['#8a6048','#3a2628']))
    if t<.42:c.save();c.translate(960,-200+1000*(t/.42)**2);c.rotate(t*300);taza(c,0,0,2.2);c.restore()
    else:
        k=(t-.42)*.62;anicos(c,960,830,2.2,k)
        if k<.12:c.drawPaint(F('#ffffff',.5*(1-k/.12)))
TR=at('martes',5,'rozó')+.85;pl(TR,rompe,z=(1.0,1.08),sh=.4)
pl(at('martes',6)+.9,lambda c,u,t,T:(fondo(c,('co0','dia',1),BG['co0']('dia',1),T,dim=.3),c.drawRect(S.Rect.MakeLTRB(-60,600,2000,1200),LG(0,600,0,1100,['#8a6048','#3a2628'])),anicos(c,960,720,2.7,2,4)),z=(1.15,1.0))
pl(at('martes',7),cer('abuelo','co0','dia',L=1,op=.8,brow=-1.1,ly=.7),z=(1,1.06))
pl(at('martes',7,'agachó'),lambda c,u,t,T:(cocina(c,T,'dia',0,mesa=False),persona(c,1150,560,.95,'abuelo',T,'dia',lx=-.4,ly=1,op=.6,brow=-1,legs=False,lit=.8,la=((-170,300),(-190,lp(440,330,abs(math.sin(t*2))))),lg=1),anicos(c,900,1000,1.1,2,4),persona(c,520,440,.8,'nora',T,'dia',lx=.7,ly=.4,bo='t',brow=-1.2,lit=.8,la=((-120,280),(-60,330)),ra=((120,280),(60,330)))),z=(1,1.08),f=(900,640))
pl(at('martes',8),cer('nora','co0','dia',L=1,bo='t',brow=-1.3,ly=.5,op=.8),z=(1,1.07))
pl(at('martes',8,'algo'),cer('nora','co0','noche',L=.5,bo='o',brow=-.8,lx=.3,op=1.2,s=2.7),z=(1,1.12))
# ===== MIERCOLES
# acto miercoles
pl(at('miercoles',0),ext('noche',isla=(1350,900,1.0)),z=(1.0,1.08),f=(800,300),tr=.5)
pl(at('miercoles',0,'Nora'),cup('noche',1,[dict(k='nora',x=900,y=440,s=.74,back=True,ra=((150,230),(150,130)),sen=18)],extra=lambda c,u,t,T:frase(c,T,wd('miercoles',0,[('¿quién','¿Quién',0),('eres?','eres?',0)]),col='#ff9a7a')),z=(1,1.05))
pl(at('miercoles',1),cer('nora','cup','noche',lx=lambda u,t:.4*math.sin(t),op=1.1,brow=-.5,L=.6),z=(1,1.08))
pl(at('miercoles',2),mensaje(wd('miercoles',2,[('mañana','Mañana',0),('llega','llega',0),('un','un',0),('bote','bote',0),('vacío','vacío',0)])),z=(1,1.05))
pl(at('miercoles',3),cer('nora','co0','noche',op=.75,L=.35,ly=-.5),z=(1,1.05))
def corre(c,u,t,T):playa(c,T,'alba',sur=sur3(T));persona(c,lp(150,700,ss(u*1.4)),500+abs(math.sin(t*8))*-22*(u<.7),.68,'nora',T,'alba',lx=.8,op=1.1,bo='o',lit=.7)
pl(at('miercoles',3,'Al'),corre,z=(1.0,1.03))
pl(at('miercoles',4),cer('nora','pla','alba',lx=lambda u,t:.8*math.sin(t*1.3),op=.85,L=1,wind=.4),z=(1,1.06))
pl(at('miercoles',4,'Ya'),lambda c,u,t,T:(playa(c,T,'alba',b=ss(u*.8)),persona(c,lp(620,430,u),500,.68,'nora',T,'alba',lx=-.7 if u<.45 else .8,op=1.15 if u>.45 else .8,lit=.7,back=u<.4)),z=(1,1.12),f=(1100,640))
pl(at('miercoles',5),lambda c,u,t,T:(playa(c,T,'alba',b=1),persona(c,560,480,.7,'nora',T,'alba',lx=.8,ly=.4,op=1.15,bo='o',brow=-.7,lit=.7)),z=(1.1,1.3),f=(860,720))
def dentro(c,u,t,T):
    c.drawRect(S.Rect.MakeLTRB(-60,-60,2000,1200),LG(0,0,0,1080,['#a87a58','#5a3c30']))
    for i in range(7):c.drawLine(-60,120+i*160,2000,90+i*165,K('#3a2620',9,.7));c.drawLine(-60,130+i*160,2000,100+i*165,K('#d8a880',3,.35))
    for x in(330,1600):c.drawPath(pt(f'M {x} -60 Q {x+60} 540 {x} 1200'),K('#6b4634',60))
    el(c,900,900,560,90,F('#7fb4d8',.32,8));c.drawCircle(1250,520,230,F('#000010',.35,24));
    linterna(0,62,2.6)(c,620,560);reloj(c,1240,500,.62,T)
pl(at('miercoles',5,'adentro'),dentro,z=(1.0,1.15))
def lint(c,u,t,T):
    fondo(c,('pla','alba',1),BG['pla']('alba',1),T,dim=.15);c.save();c.translate(960,560);c.rotate(-90);c.scale(5.2,5.2);linterna(0)(c,0,-10);c.restore()
    a=ss((T-at('miercoles',6,'eme'))/.4);b=ss((T-at('miercoles',6,'uve'))/.4);tx(c,'M',1010,600,150,F('#e8eef4',a),'hand');tx(c,'V',1120,600,150,F('#e8eef4',b),'hand')
pl(at('miercoles',6),lint,z=(1,1.12))
pl(at('miercoles',6,'Martín'),lambda c,u,t,T:(fondo(c,('co0','noche',1),BG['co0']('noche',1),T,dim=.2),foto_(c,1010,430,1.9)),z=(1.2,1.4),f=(930,420))
pl(at('miercoles',6,'papá'),cer('nora','pla','alba',L=1,bo='o',brow=-1.4,op=1.15,wind=.4),z=(1,1.08))
rl=lambda c,u,t,T:(fondo(c,('pla','alba',1),BG['pla']('alba',1),T,dim=.3),reloj(c,960,540,1.55,T))
pl(at('miercoles',7),rl,z=(1.0,1.1))
pl(at('miercoles',8),lambda c,u,t,T:(fondo(c,('pla','alba',1),BG['pla']('alba',1),T,dim=.3),reloj(c,760,540,1.9,T),c.drawCircle(1250,540,0,F('#ffffff'))),z=(1.2,1.35),f=(1180,540))
pl(at('miercoles',9),cer('nora','pla','alba',L=.9,bo='o',brow=-1,op=1.25,s=2.7,wind=.4),z=(1,1.14))
# ===== JUEVES
# acto jueves
rm=lambda c,u,t,T:reloj(c,960,788,.13,T)
pl(at('jueves',0),coc('noche',[dict(k='nora',x=640,y=410,s=.8,lx=.7,brow=-.6),dict(k='abuelo',x=1240,y=380,s=.86,lx=-.6,ly=.7,op=1)],cu=0,mesa_=lambda c,u,t,T:reloj(c,940,792,.16,T)),z=(1,1.1),tr=.5)
pl(at('jueves',0,'envejeció'),cer('abuelo','co0','noche',L=.7,op=1.1,brow=-1.3,ly=.5,bo='o'),z=(1,1.1))
pl(at('jueves',1),cer('abuelo','co0','noche',L=.6,op=.95,brow=-.5,bo='h',lx=-.2,s=2.6),z=(1.04,1.12))
pl(at('jueves',1,'No'),cer('nora','co0','noche',L=.7,op=1.1,brow=-1,lx=.4,bo='n'),z=(1,1.05))
pl(at('jueves',2),cer('abuelo','co0','noche',L=.7,op=.8,brow=-1,bo='h',ly=.5,x=800),z=(1,1.05))
AB=[dict(k='abuelo',x=860,y=380,s=.8,back=True)]
pl(at('jueves',2,'Él'),cup('recuerdo',1,AB,q=None),z=(1,1.06),tr=.35)
pl(at('jueves',3),ext('recuerdo',isla=(400,740,.75),bt=lambda u,t,T:dict(x=1350-t*20,s=.3,i=3,luz=1)),z=(1,1.08),f=(1100,600))
pl(at('jueves',3,'luz'),cup('recuerdo',1,AB,fogk=1.3),z=(1.05,1.18),f=(1150,540))
pl(at('jueves',4),lambda c,u,t,T:(fondo(c,('co0','noche',1),BG['co0']('noche',1),T,dim=.35),papel(c,960,560,lp(620,1200,ss(t-1.8)),lp(360,680,ss(t-1.8)),2,[('Apagues el faro',0,40,cl((T-at('jueves',4,'Apagues'))*1.1),'#2a2a4a',165,.5)] if T>at('jueves',4,'Apagues') else [],rayas=False,col='#e8d6ae',folds=True)),z=(1,1.08))
pl(at('jueves',5),cer('abuelo','co0','noche',L=.7,op=.75,brow=-1.3,bo='h',ly=.3),z=(1,1.06))
pl(at('jueves',5,'Lo'),ext('recuerdo',isla=(900,790,.95),win=1,on=lambda u,t,T:1 if t<.35 else 0,extra=lambda c,u,t,T:c.drawPaint(F('#02040c',.4*ss((t-.35)*4)))),z=(1.2,1.1),f=(900,280),tr=.2)
pl(at('jueves',6),ext('recuerdo',isla=None,bt=lambda u,t,T:dict(x=960,s=.6,i=6,luz=.8)),z=(1.2,1.0),f=(960,700))
pl(at('jueves',6,'dejó'),ext('recuerdo',isla=(260,740,.6),on=0,win=0,fogk=1.3,bt=lambda u,t,T:dict(x=1300+t*35,s=.3-.03*t,i=3,luz=1-ss(u*1.3),rojo=1-ss(u*1.2)),extra=lambda c,u,t,T:c.drawPaint(F('#02040c',.5*u))),z=(1,1.1),f=(1200,600))
pl(at('jueves',7),reglas(2),z=(1.1,1.0))
pl(at('jueves',7,'El'),coc('noche',[dict(k='abuelo',x=1080,y=380,s=.86,lx=-.6,op=.9,brow=-.8,la=((-190,260),(-300,250))),dict(k='nora',x=760,y=420,s=.8,lx=.6,ly=-.3,brow=-.7)],cu=0,mesa_=lambda c,u,t,T:reloj(c,1330,792,.16,T)),z=(1.05,1.14))
pl(at('jueves',8),cer('abuelo','co0','noche',L=.55,op=1.05,brow=1,bo='h',s=2.6),z=(1,1.1))
pl(at('jueves',9),cer('nora','co0','noche',L=.7,op=.9,brow=-.8,lx=-.4,ly=.4),z=(1,1.05))
def manos(c,u,t,T):
    c.drawRect(S.Rect.MakeLTRB(-60,-60,2000,1200),LG(0,0,0,1080,['#0c1838','#050a1c']));t0=at('jueves',10)
    for i,(nm,col,seq) in enumerate((('rápida','#8fe0c0','.... --- .-.. .-'),('torpe','#ff9a7a','.. ..   -- -  .- ..   .  -'),('la luz','#ffd27a','.... ---     .-.. .-'))):
        a=ss((t-[1.2,4.2,6.6][i])*2)
        if a<=0:continue
        y=300+i*240;x=520;rotulo(c,nm,420,y+20,60,a,col,'hand',al=1)
        for j,ch in enumerate(seq):
            if (t-[1.2,4.2,6.6][i])*(9 if i==0 else 5)<j:break
            if ch==' ':x+=(34 if i!=1 else 26);continue
            l=74 if ch=='-' else 24;rr(c,x,y-12+(6*math.sin(j*5) if i==1 else 0),l,24,12,F(col));glow(c,x+l/2,y,60,col,.25);x+=l+16
        if i==2 and t>9.0:
            k=ss((t-9.0)*2);cx=520+4*40+34+3*90+75;c.drawRoundRect(S.Rect.MakeXYWH(cx-85,y-48,170*k,96),20,20,K('#ff5a45',7));rotulo(c,'pausa',cx,y+112,56,k,'#ff8a70','hand')
pl(at('jueves',10),cup('noche',1,[dict(k='nora',x=900,y=440,s=.74,back=True)]),z=(1,1.05),f=(1100,540))
pl(at('jueves',10)+1.0,manos,z=(1,1.03))
pl(at('jueves',11),cer('nora','co0','noche',L=.7,op=.95,brow=.4,lx=.6,ly=-.5,tilt=3),z=(1,1.06))
pl(at('jueves',11,'Pero'),cer('nora','co0','noche',L=.5,op=1.05,brow=-.8,lx=0,s=2.7),z=(1,1.1))
# ===== VIERNES
# acto viernes
BT=lambda x,s,i=3:(lambda u,t,T:dict(x=x,s=s,i=i,rojo=.45+.55*(math.sin(T*5)>-.3)))
pl(at('viernes',0),ext('tormenta',isla=(620,720,.8),amp=1.3),z=(1.0,1.1),sh=1,tr=.4)
pl(at('viernes',1),cup('tormenta',1,[dict(k='nora',x=lambda u,t:1640-520*ss(u*1.3),y=430,s=.74,lx=-.7,op=1.1,brow=.5,bo='g')],q=None),z=(1,1.06),sh=.5)
pl(at('viernes',1,'preg'),cup('tormenta',1,[dict(k='nora',x=900,y=440,s=.74,back=True,wind=.2,ra=((150,230),(150,130)),sen=18)],q=None,extra=lambda c,u,t,T:frase(c,T,[(a.upper(),at('viernes',1,b)) for a,b in(('¿dónde','¿Dónde'),('está','está'),('mi','mi papá'.split()[0]),('papá?','papá'))],col='#ff9a7a')),z=(1.02,1.08),sh=.4)
AF=[('apagues','Apagues',0),('el','el',0),('faro','faro',0)]
pl(at('viernes',2),cup('tormenta',1,[dict(k='nora',x=780,y=440,s=.74,back=True,wind=.3)]),z=(1.05,1.2),f=(1150,540),sh=.4)
pl(at('viernes',2,'Nora'),mensaje(wd('viernes',2,[('apagues','Apagues',0),('el','el',0),('faro','faro',0)]),m='tormenta',niebla=True),z=(1,1.05),sh=.3)
pl(at('viernes',3)-.2,mensaje(wd('viernes',3,AF),m='tormenta',niebla=True,col='#ff8a60'),z=(1.06,1.12),sh=.6)
pl(at('viernes',3,'Las'),cer('nora','cup','tormenta',op=1.2,brow=-1.2,bo='o',lx=-.3),z=(1,1.1))
pl(at('viernes',4),cer('nora','cup','tormenta',op=1.15,brow=-.8,ly=.8,lx=.4),z=(1,1.05))
pl(at('viernes',4,'Muy'),ext('tormenta',isla=None,amp=1.3,bt=BT(1100,.26,3)),z=(1.0,1.7),f=(1100,680),sh=.5)
pl(at('viernes',5),cer('nora','cup','tormenta',op=1.0,brow=-1,lx=lambda u,t:math.sin(t*2.5)*.8,bo='h'),z=(1,1.06))
pl(at('viernes',5,'acertó'),lambda c,u,t,T:(c.drawPaint(F('#0a1024')),anicos(c,960,640,2.6,2,4),glow(c,960,600,700,'#4a90ff',.25)),z=(1,1.06))
pl(at('viernes',5,'Acertó',1),lambda c,u,t,T:playa(c,T,'alba',b=1),z=(1.2,1.26),f=(960,760))
pl(at('viernes',5,'¿Por'),mensaje([],m='tormenta',niebla=True),z=(1,1.12),sh=.4)
pl(at('viernes',6),interruptor(),z=(1.0,1.1),f=(840,440),sh=.4)
pl(at('viernes',6,'abuelo'),cup('tormenta',1,[dict(k='nora',x=1080,y=420,s=.74,lx=.9,op=1.15,brow=-1.2,bo='g')]),z=(1.1,1.2),f=(1500,520),sh=1.6)
pl(at('viernes',6,'¡No'),cer('abuelo','co0','tormenta',brow=-.6,bo='h',op=1.2,s=2.5,L=.5),z=(1,1.1),sh=1)
CD=[('10',at('viernes',7)),('9',at('viernes',7,'Nueve')),('8',at('viernes',7,'Ocho'))]
pl(at('viernes',7),interruptor(lambda T:[q for q in CD if T>=q[1]-.05][-1] if T>=CD[0][1]-.05 else None,dedo=lambda u,t:.12*u),z=(1.0,1.2),f=(760,500),sh=.8)
pl(at('viernes',8),cer('nora','cup','tormenta',op=lambda u,t:.6+.6*ss(t*2-1),brow=-1.2,ly=.9,lx=-.4,bo='g'),z=(1,1.08))
DOS=lambda a,b,no1=0,no2=0:[('Toques la taza azul',-340,-150,a,'#2a2a4a',106),('Apagues el faro',-340,90,b,'#2a2a4a',106)]+([('NO',-575,-150,1,'#d0281e',165)] if no1 else [])+([('NO',-575,90,1,'#d0281e',165)] if no2 else [])
pl(at('viernes',8,'cuaderno'),cuaderno(lambda T:DOS(1,1),m='tormenta',rot=-6),z=(.96,1.08),sh=.3)
def marca(c,u,t,T):
    for y,w in((420,at('viernes',9)),(660,at('viernes',9,'Apagues'))):
        k=ss((T-w)*1.2);c.drawLine(640,y+30,640+780*k,y+30-20*k,K('#f0b429',16,.55))
pl(at('viernes',9),cuaderno(lambda T:DOS(1,1),m='tormenta',rot=0,seg=marca),z=(1.1,1.14))
pl(at('viernes',10),cer('nora','cup','tormenta',op=1.05,brow=.6,lx=.4,bo='h'),z=(1,1.06))
def apa(c,u,t,T):
    c.drawPaint(F('#0a1228'));k=ss((T-at('viernes',10,'apaga'))*4);rotulo(c,'APAGUES EL FARO',960,480,120,1,'#ff8a70',f='mono');w=c and 540*ss((T-at('viernes',10,'apagues'))*1.4-1);c.drawLine(960-w,440,960+w,440,K('#ff5a45',12) if w>5 else F('#000000',0))
    rotulo(c,'APAGA EL FARO',960,690,120,k,'#8fe0a8',f='mono')
pl(at('viernes',10,'dice'),apa,z=(1,1.05))
pl(at('viernes',10,'menos'),cer('nora','cup','tormenta',op=1.2,brow=-.4,lx=0,s=2.8,bo='o'),z=(1,1.12))
def hueco(c,u,t,T):
    for y in(420,660):a=.5+.5*math.sin(t*7);c.drawRoundRect(S.Rect.MakeXYWH(385,y-110,190,150),16,16,K('#d0281e',7,a))
pl(at('viernes',11),cuaderno(lambda T:DOS(1,1),m='tormenta',rot=0,seg=hueco),z=(1.05,1.25),f=(560,560))
pl(at('viernes',12),ext('niebla',isla=(420,740,.7),fogk=1.4,q='L'),z=(1,1.08))
def come(c,u,t,T):
    mensaje([('NO',0),('APAGUES',0),('EL',0),('FARO',0)],m='niebla')(c,u,t,T);a=ss(u*1.5);el(c,520,900,lp(20,190,a),lp(10,85,a),F('#93a8c0',a,22));el(c,470+20*math.sin(t*2),880,130*a,70*a,F('#b9cadc',.8*a,24))
pl(at('viernes',12,'niebla',1),come,z=(1,1.05))
golpe=lambda t:1+.5*max(0,1-t*5)
def no1(c,u,t,T):cuaderno(lambda T:DOS(1,1,1,T>at('viernes',14)),m='tormenta',rot=0)(c,u,t,T)
pl(at('viernes',13)+.1,no1,z=(1.12,1.08),f=(700,480),sh=1.5)
pl(at('viernes',14)+.1,no1,z=(1.22,1.1),f=(700,600),sh=2)
pl(fin('viernes',14)+.35,cer('nora','cup','tormenta',op=1.3,brow=-1.3,bo='o',s=2.8),z=(1,1.12),sh=.4)
# ===== CLIMAX
# acto climax
pl(at('climax',0),mensaje([],m='tormenta',fogk=.4),z=(1,1.15))
pl(at('climax',0,'nadie'),cer('abuelo','co0','tormenta',op=.9,brow=-1.3,bo='n',L=.5),z=(1,1.06))
pl(at('climax',1),interruptor(dedo=lambda u,t:.12*(1-ss(t*4))),z=(1.1,1.0),f=(840,440))
pl(at('climax',1,'abrió'),cup('tormenta',1,[dict(k='nora',x=960,y=430,s=.76,lx=.8,op=1.15,bo='h',la=lambda u,t:((-190,200),(-260,60+20*math.sin(t*9)))),dict(k='abuelo',x=lambda u,t:1640-260*ss(u*1.5),y=380,s=.82,lx=-.7,op=1.1,brow=-1,bo='o')],puerta=1),z=(1,1.08),f=(1200,540),sh=.5)
pl(at('climax',2),ext('tormenta',isla=(900,790,.95),amp=1.3,on=lambda u,t,T:apag(T)*(1 if T<at('climax',2,'apagó')-.5 else (math.sin(T*50)>0)),win=lambda u,t,T:apag(T)),z=(1.15,1.05),f=(900,300),sh=.6)
pl(at('climax',3),cup('tormenta',0,[dict(k='nora',x=880,y=430,s=.74,lx=.5,op=1.2,brow=-1.2,bo='o'),dict(k='abuelo',x=1300,y=380,s=.82,lx=-.5,op=1.1,brow=-1)],bt=BT(1180,.13)),z=(1,1.07),sh=.7)
pl(at('climax',3,'Oscuridad'),ext('tormenta',isla=(620,720,.8),on=0,win=0,amp=1.3,bt=BT(1450,.2),extra=lambda c,u,t,T:c.drawPaint(F('#02040c',.35))),z=(1,1.06),sh=.5)
pl(at('climax',4),cer('abuelo','cup','tormenta',o=0,L=.3,op=1.15,brow=-1.4,bo='h',shake=1),z=(1,1.12))
pl(at('climax',5),cer('nora','cup','tormenta',o=0,L=lambda u=0,t=0:0 if 0 else .4 if 0 else .4 if 0 else .4 if 0 else .4 if 0 else .4 if 0 else .4 if 0 else .4) if 0 else cer('nora','cup','tormenta',o=0,L=.45,op=1.0,brow=.9,bo='g',ra=((190,220),(130,120)),hold=linterna(0,-8,.8),s=1.9,y=460),z=(1,1.08))
pl(at('climax',5,'linterna',1),cer('nora','cup','tormenta',o=0,L=.8,op=1.05,brow=.9,bo='n',ra=((190,220),(130,120)),hold=linterna(1,-8,.8),s=2.3,y=500),z=(1,1.06))
def lenteg(c,u,t,T):
    fondo(c,('cup','tormenta',0),BG['cup']('tormenta',0),T,dim=.35);k=ss((t-.5)*1.6);o=k if T<at('climax',7)-1.6 else on('N',T)
    if o>.02:c.drawPath(poly([(960,520),(2300,220),(2300,860)]),LG(960,0,2000,0,[('#fff0b8',.75*o),('#ffe0a0',.12*o)],None,True))
    lente(c,960,540,1.35,0,T,manual=o);linterna(o,0,1.5)(c,960,lp(1150,690,k))
pl(at('climax',6),lenteg,z=(1.1,1.0))
SE=lambda q,k=1:(lambda u,t,T:on(q,T)*k)
def haz(c,x,y,o,tx_,ty_):
    if o>.02:
        c.drawPath(poly([(x,y-8),(tx_,ty_-90),(tx_,ty_+90),(x,y+8)]),LG(x,0,tx_,0,[('#fff0b8',.85*o),('#ffe0a0',.18*o)],None,True));glow(c,x,y,420,'#ffe0a0',.8*o)
fz=lambda c,u,t,T:haz(c,470,166,on('N',T),2300,760)
pl(at('climax',6,'Y'),ext('tormenta',isla=(470,740,.8),on=0,win=0,amp=1.3,bt=BT(1480,.24),extra=lambda c,u,t,T:haz(c,470,166,1 if T<at('climax',6,'señales') else .5+.5*math.sin(T*20),2300,760)),z=(1,1.06),sh=.5)
pl(at('climax',7),ext('tormenta',isla=(470,740,.8),on=0,win=0,amp=1.2,bt=BT(1480,.24),extra=lambda c,u,t,T:(fz(c,u,t,T),c.drawRect(S.Rect.MakeLTRB(-100,740,2100,1300),LG(0,740,0,900,[('#02040c',0),('#02040c',.7)])),letras(c,T,p1,y=930))),z=(1,1.04),sh=.4)
pl(at('climax',8),cer('nora','cup','tormenta',o=0,op=.95,brow=1,bo='g',L=.6,lx=.4,extra=lambda c,u,t,T:c.drawPaint(F('#ffe1a0',.25*on('N',T),add=True))),z=(1,1.12),sh=.5)
def ola(c,u,t,T):
    mar(c,T,'tormenta',None,amp=1.4,bt=dict(x=1000,s=.32,i=4,rojo=1 if t<1.5 else 0) if t<1.75 else None,ray=rayo(T,RAY))
    h=ss(t/1.9)*470 if t<2.2 else lp(470,90,ss((t-2.2)/1.6))
    for m_,(x0,wL,wR,hh,by,c1,c2,al) in enumerate(((820,620,380,.72,900,'#33475f','#0c1626',.5),(1120,760,330,1,985,'#48617f','#0a1322',.95))):
        yy=lambda x,q=0:by+q-h*hh*(math.exp(-((x-x0)/(wL if x<x0 else wR))**2*2.2))*(1-q/520)+12*math.sin(x/95+t*3+m_)+6*math.sin(x/37-t*4)
        xs=range(-80,2020,16);P_=[(x,yy(x)) for x in xs];c.drawPath(poly(P_+[(2020,1300),(-80,1300)]),LG(0,by-h*hh,0,1080,[c1,c2]))
        for q,wd_,a_ in((0,8,al),(34,4,.35),(86,3.5,.25),(160,3,.18),(250,3,.12)):
            l=P();l.addPoly([S.Point(x,yy(x,q)+q*.15) for x in xs],False);c.drawPath(l,K('#dbe8f6',wd_ if q else 5,a_))
        if m_:
            rr_=random.Random(4)
            for g in range(46):
                x=x0+(rr_.random()-.62)*620;v=(t*(.6+rr_.random())+rr_.random())%1;c.drawCircle(x+v*130,yy(x)-10-90*v*(1-v)*4*rr_.random()*h/470,2+5*rr_.random()*(1-v),F('#eaf3ff',.75*(1-v)*h/470))
    lluvia(c,T,.8)
pl(at('climax',9),ola,z=(1,1.08),sh=.6)
pl(fin('climax',9)+.75,cer('nora','cup','tormenta',o=0,op=1.1,brow=-1.5,bo='o',L=.35,s=2.7),z=(1,1.1))
pl(at('climax',10),ext('tormenta',isla=None,amp=1.1,bt=lambda u,t,T:dict(x=1000,s=.32+.05*t,i=5,rojo=1,luz=.4)),z=(1,1.1),sh=.4)
pl(at('climax',10,'Mucho'),ext('tormenta',isla=None,amp=1.0,bt=lambda u,t,T:dict(x=980,s=.8+.06*t,i=7,rojo=1,luz=1)),z=(1,1.08),sh=.4)
pl(at('climax',11),coc if 0 else cup('tormenta',0,[dict(k='nora',x=800,y=440,s=.74,back=True),dict(k='abuelo',x=1050,y=380,s=.82,back=True)],q='B',bt=lambda u,t,T:dict(x=1240,s=.2,i=3,rojo=1)),z=(1,1.12),f=(1150,560))
pl(at('climax',12),lambda c,u,t,T:(mar(c,T,'tormenta',None,hz=560,bt=dict(x=960,s=.7,i=5,rojo=1,luz=.5),fogk=.5),punto(c,935,620,on('B',T),s=2.6),c.drawRect(S.Rect.MakeLTRB(-100,740,2100,1300),LG(0,740,0,900,[('#02040c',0),('#02040c',.7)])),letras(c,T,n1,y=930)),z=(1,1.05))
def llora(c,x,y,s,t):
    for i,sx in enumerate((-1,1)):
        k=(t*.45+i*.5)%1;el(c,x+sx*46*s,y+(34+k*52)*s,5*s,8*s,F('#bfe4ff',.9*(1-k*.5)));el(c,x+sx*46*s-1.5*s,y+(32+k*52)*s,1.8*s,2.6*s,F('#ffffff'))
pl(fin('climax',12)+.3,cer('nora','cup','tormenta',o=0,op=1.05,brow=-1.6,bo='S',L=.7,extra=lambda c,u,t,T:llora(c,960,520,2.35,t)),z=(1,1.12))
# ===== AMANECER
# acto amanecer
pl(at('amanecer',0),lambda c,u,t,T:muelle(c,T,'alba',sur=sur3(T),bx=lp(1500,1330,ss(u))),z=(1.0,1.03),tr=.9)
pl(at('amanecer',1),lambda c,u,t,T:(muelle(c,T,'alba'),persona(c,lp(1080,860,ss(u*1.2)),430+abs(math.sin(t*5))*-10*(u<.8),.76,'martin',T,'alba',lx=-.5,bo='s',lit=.6)),z=(1.05,1.15),f=(900,560))
pl(at('amanecer',1,'barba'),cer('martin','mue','alba',L=1,bo='s',lx=-.3),z=(1,1.07))
pl(at('amanecer',2),cer('martin','mue','alba',L=1,bo='h',lx=-.4,op=.95,ra=((190,240),(200,120)),s=2.0,y=460),z=(1,1.05))
pl(at('amanecer',2,'apagó'),ext('recuerdo',isla=None,fogk=1.3,bt=lambda u,t,T:dict(x=960+260*math.sin(t*.9),s=.5,i=5,luz=1)),z=(1.05,1.12))
pl(at('amanecer',2,'Hasta'),lambda c,u,t,T:(mar(c,T,'recuerdo',None,amp=.8),bote(c,900+t*60,800+8*math.sin(t*1.4),.9,'recuerdo',.05*math.sin(t*1.3))),z=(1,1.06))
pl(at('amanecer',3),rl,z=(1.1,1.2))
pl(at('amanecer',3,'Para'),cer('abuelo','mue','alba',L=.9,op=1.1,brow=-1.4,bo='o'),z=(1,1.08))
pl(at('amanecer',4),lambda c,u,t,T:(muelle(c,T,'alba'),persona(c,860,430,.76,'martin',T,'alba',lx=-.8,op=1.1,lit=.6),persona(c,430,490,.72,'nora',T,'alba',lx=.8,ly=-.3,brow=-1.4,bo='t',lit=.6)),z=(1.05,1.15),f=(650,560))
pl(at('amanecer',4,'¿Nora'),cer('martin','mue','alba',L=1,bo='h',lx=-.5,ly=.3,op=1.2,brow=-1.2),z=(1,1.06))
pl(fin('amanecer',4)+.2,cer('nora','mue','alba',L=1,bo='S',brow=-1.6,op=.95,extra=lambda c,u,t,T:llora(c,960,520,2.35,t)),z=(1,1.08))
pl(at('amanecer',5),cer('abuelo','mue','alba',L=1,op=.8,brow=-1.4,bo='n',lx=.3),z=(1,1.06))
pl(at('amanecer',5,'taza')-.25,lambda c,u,t,T:(fondo(c,('mue','alba',1),BG['mue']('alba',1),T),[(c.drawLine(960+sx*620,1200,960+sx*200,700,K('#1c2d4a',170)),c.drawLine(960+sx*620,1200,960+sx*200,700,K('#2c4468',152)),mano(c,960+sx*150,640,sx*-60,KD['abuelo']['sk'],KD['abuelo']['sh'],0,3.2)) for sx in(-1,1)],taza(c,950,640,3.4,1,1,T)),z=(1.0,1.1))
pl(fin('amanecer',5)+.1,lambda c,u,t,T:(muelle(c,T,'alba'),persona(c,560,420,.8,'abuelo',T,'alba',lx=.3,op=.5,bo='s',lit=.6,ra=((150,260),(210,230))),persona(c,840,430,.76,'martin',T,'alba',lx=-.3,op=.5,bo='S',lit=.6,la=((-150,260),(-210,240))),persona(c,705,540,.72,'nora',T,'alba',bo='S',op=.4,lit=.6)),z=(1.1,1.22),f=(700,600))
# ===== TREINTA
# acto treinta
pl(at('treinta',0),ext('alba',isla=(900,790,.95)),z=(1.0,1.08),tr=.8)
pl(at('treinta',0,'¿Quién'),lambda c,u,t,T:mar(c,T,'noche',None,norte=.5+.5*math.sin(T*3),hz=560,nx=960,ns=1.6),z=(1,1.2),f=(960,555),tr=.4)
def anos(c,u,t,T):
    n=['tarde','noche','alba','dia'][int(t*3.2)%4];mar(c,T*3,n,(900,790,.95),on=1 if n!='dia' else 0);y=min(30,int(u*1.5*30));rotulo(c,f'+{y} años',1430,300,120,1,'#ffffff')
pl(at('treinta',1),anos,z=(1,1.1),f=(900,500))
pl(at('treinta',1,'Ahora'),cer('nora43','cup','noche',L=.75,bo='s',scarf=True,lx=-.2),z=(1,1.08))
N43=lambda **k:dict(dict(k='nora43',x=880,y=390,s=.78,back=True,scarf=True),**k)
pl(at('treinta',2),cup('noche',1,[N43()],q=None),z=(1,1.08))
pl(at('treinta',2,'muy'),lambda c,u,t,T:mar(c,T,'noche',None,norte=.9*(math.sin(T*9)>0),hz=560,nx=960,ns=1.2),z=(1,1.2),f=(960,555))
pl(at('treinta',3),morsecard(h4),z=(1,1.08),f=(960,560))
pl(at('treinta',4),cer('nora43','cup','noche',L=.65,op=1.25,brow=-1.2,bo='o',scarf=True),z=(1,1.08))
def oo(c,u,t,T):
    c.drawRect(S.Rect.MakeLTRB(-60,-60,2000,1200),LG(0,0,0,1080,['#0c1838','#050a1c']));x=430
    for j,ch in enumerate('.... --- | .-.. .-'):
        if t*9<j:break
        if ch==' ':x+=34;continue
        if ch=='|':k=ss((t-1.0)*3);c.drawRoundRect(S.Rect.MakeXYWH(x-10,480,170*k,120),20,20,K('#ff5a45',8));x+=180;continue
        l=84 if ch=='-' else 28;rr(c,x,526,l,28,14,F('#ffd27a'));glow(c,x+l/2,540,80,'#ffd27a',.3);x+=l+18
pl(at('treinta',4,'pausa'),oo,z=(1,1.06))
pl(at('treinta',5),cer('nora43','cup','noche',L=.7,op=1.1,brow=-1.4,bo='o',s=2.7,scarf=True),z=(1,1.06))
pl(at('treinta',5,'Era',1),lambda c,u,t,T:(cupula(c,T,'noche',1),persona(c,700,390,.8,'nora43',T,'noche',scarf=True,lx=.8,op=1.1,lit=.3),c.saveLayerAlpha(None,150),persona(c,1230,440,.76,'nora',T,'noche',lx=-.8,bo='s',lit=.9,la=((-150,230),(-150,130)),holdl=linterna(on('L',T)*0+.5+.5*math.sin(T*8),-18)),c.restore()),z=(1,1.1))
pl(at('treinta',6),cer('nora43','cup','noche',L=.75,op=1.05,brow=.3,bo='s',scarf=True,ra=((190,240),(130,130)),hold=linterna(0,-8,.8),s=2,y=470),z=(1,1.06))
pl(at('treinta',6,'contestó'),cup('noche',1,[N43(ra=((150,230),(150,130)),sen=18)],q=None,extra=lambda c,u,t,T:frase(c,T,wd('treinta',6,[('hola,','Hola',0),('nora','Nora',0)]))),z=(1,1.06))
pl(at('treinta',7),ext('niebla',isla=(560,740,.8),fogk=1.3),z=(1,1.1),f=(1000,560))
pl(at('treinta',7,'Por'),cer('nora43','cup','niebla',L=.6,op=1,brow=.9,bo='g',scarf=True,extra=lambda c,u,t,T:c.drawPaint(F('#ffe1a0',.25*on('N',T),add=True))),z=(1,1.08))
def tresno(c,u,t,T):
    ext('niebla',isla=None,fogk=1.3)(c,u,t,T)
    for i in range(3):
        w=at('treinta',7,'¡No',i)
        if T>w:k=bk((T-w)/.25);c.save();c.translate(480+i*480,430);c.scale(k,k);tx(c,'NO',0,70,250,F('#ff5a45',.5,24),'mono');tx(c,'NO',0,70,250,F('#fff0e4'),'mono');c.restore()
    if T>at('treinta',7,'¡No',2):frase(c,T,[('APAGUES',at('treinta',7,'apagues')),('EL',at('treinta',7,'el',-1)),('FARO',at('treinta',7,'faro'))],y=880)
pl(at('treinta',7,'¡No')-.1,tresno,z=(1,1.05),sh=.6)
pl(at('treinta',8),ext('tormenta',isla=(620,720,.8),amp=1.2,norte=lambda u,t,T:on('N',T)),z=(1,1.08))
pl(at('treinta',8,'también'),cup('recuerdo',1,AB,q='N'),z=(1,1.1),f=(1000,520),tr=.3)
pl(at('treinta',9),cer('nora43','cup','noche',L=.8,op=.75,brow=-.3,bo='s',scarf=True),z=(1,1.08))
pl(at('treinta',9,'Listo'),cup('noche',1,[N43(back=False,x=lambda u,t:900+50*t,lx=.7,bo='s',op=.8)],q=None),z=(1,1.05))
VE='#5dffb0'
vd=lambda c,u,t,T:c.drawPaint(F(VE,.20*on('S',T),add=True))
pl(at('treinta',10),cer('nora43','cup','noche',L=.6,op=lambda u,t:.8+.45*ss(t*2-2),brow=-.8,bo='n',lx=lambda u,t:.7-ss(t*1.6-1.6),scarf=True,extra=vd,s=2.6),z=(1,1.12))
def otra(c,u,t,T):cupula(c,T,'noche',1,q if 0 else 0);punto(c,1180,554,on('S',T),VE,1.4);persona(c,860,390,.78,'nora43',T,'noche',back=True,scarf=True,lit=.25)
pl(at('treinta',11),otra,z=(1,1.15),f=(1150,540))
pl(at('treinta',11,'Pero'),lambda c,u,t,T:(mar(c,T,'noche',None,hz=560),punto(c,960,554,on('S',T),VE,2)),z=(1,1.12),f=(960,555))
pl(at('treinta',11,'era'),cer('nora43','cup','noche',L=.5,op=1.25,brow=-1.2,bo='o',scarf=True,extra=vd),z=(1,1.12))
pl(at('treinta',12)-.1,lambda c,u,t,T:(mar(c,T,'noche',None,hz=560),punto(c,960,554,on('S',T),VE,2.2),frase(c,T,wd('treinta',12,[('ahora','Ahora',0),('mira','mira',0),('al','al',0),('sur','sur',0)]),col=VE)),z=(1,1.08))
pl(at('treinta',13),cup('noche',1,[N43()],q=None),z=(1.05,1.12),f=(880,480))
def gira(c,u,t,T):
    g=ss(t/2.2);fondo(c,('cup','noche',1),BG['cup']('noche',1),T,dim=.35*g);persona(c,960,520,2.6,'nora43',T,'noche',legs=False,scarf=True,op=1.0+.3*g,brow=-1.3,bo='o' if g>.5 else 'n',lx=.95*(1-g),L=0 if 0 else 0) if 0 else persona(c,960,520,2.6,'nora43',T,'noche',legs=False,scarf=True,op=1.0+.3*g,brow=-1.3,bo='o' if g>.5 else 'n',lx=.95*(1-g),lit=.4,tint=(lp(.7,.66,g),lp(.78,.95,g),lp(1,.95,g)));glow(c,960,1300,1200,VE,.28*g)
pl(fin('treinta',13)-.5,gira,z=(1,1.18),f=(960,520))
pl(fin('treinta',13)+2.75,nada())
# ===== CIERRE
# acto cierre
def sur_(c,u,t,T):
    mar(c,T,'noche',(420,860,.95),hz=600);punto(c,1420,594,.5+.5*sur3(T),VE,2.2)
    rotulo(c,'¿LA VISTE?',1290,330,130,ss((T-at('cierre',0,'¿La'))*3),'#fff4dc')
    for i in range(3):k=bk((T-at('cierre',0,'tres')-i*.22)/.3) if T>at('cierre',0,'tres')+i*.22 else 0;c.drawCircle(1290+(i-1)*120,420,26*k,F(VE,.95));k and glow(c,1290+(i-1)*120,420,90,VE,.4)
pl(at('cierre',0),sur_,z=(1,1.05),tr=.5)
pl(at('cierre',1),lambda c,u,t,T:(mar(c,T,'noche',(420,860,.95),hz=600),punto(c,1420,594,.5+.5*sur3(T),VE,2.2),rotulo(c,'Escríbelo en los comentarios',1290,330,66,ss(t*2),'#fff4dc'),rotulo(c,'¿minuto exacto?',1290,425,60,ss(t*2-1.2),VE,'mono')),z=(1.05,1.05))
pl(at('cierre',1,'Y'),cer('nora','cup','noche',L=.75,lx=0,op=1.1,bo='h',tk=None),z=(1,1.1))
def finc(c,u,t,T):
    mar(c,T,'noche',(960,900,.80),hz=640);rotulo(c,'¿TÚ LE HARÍAS CASO?',960,150,92,ss(t*1.5),'#fff4dc',sp=2)
    c.drawPaint(F('#02030a',ss((T-(TOT-1.0))/.9)))
pl(fin('cierre',1)-.6,finc,z=(1,1.03),tr=.4)
PL.sort(key=lambda p:p[0]);TS=[p[0] for p in PL]
def draw(c,i,T):
    t0,fn,z,f,sh,tr=PL[i];t1=TS[i+1] if i+1<len(PL) else TOT;t=T-t0;u=cl(t/(t1-t0));e=u*.75+.25*ss(u);k=lp(z[0],z[1],e)
    c.save();dx=(math.sin(T*23)+math.sin(T*37.3))*3.5*sh;dy=(math.sin(T*29)+math.sin(T*41.7))*3*sh;k=max(k,1+.012*sh)
    c.translate(f[0]+dx,f[1]+dy);c.scale(k,k);c.translate(-f[0],-f[1])
    # impide que la camara salga del cuadro dibujado
    n=c.save();fn(c,u,t,T);c.restoreToCount(n);c.restore()
def cuadro(c,T,n=0):
    i=max(0,bisect.bisect_right(TS,T)-1);tr=PL[i][5];t=T-TS[i]
    if tr and t<tr and i:
        draw(c,i-1,T);a=int(255*ss(t/tr));c.saveLayerAlpha(S.Rect.MakeWH(W,H),a);draw(c,i,T);c.restore()
    else:draw(c,i,T)
    post(c,T,n)
