# musica y efectos sintetizados + mezcla -> mezcla.wav
import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt,fftconvolve
from planos import MO,at,fin,TOT,RAY,TS
SR=44100;N=int(TOT*SR);rng=np.random.default_rng(1)
def fil(x,t,f,o=2):return sosfilt(butter(o,np.array(f)/(SR/2) if np.ndim(f) else f/(SR/2),t,output='sos'),x).astype(np.float32)
def put(b,x,t,g=1):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n,np.float32);a=int(a*SR);r=int(r*SR);a=min(a,n//2);r=min(r,n//2);e[:a]=np.linspace(0,1,a)**1.5;e[n-r:]=np.linspace(1,0,r)**1.5;return e
hz=lambda m:440*2**((m-69)/12)
def pad(ms,d,br=900):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros(n,np.float32)
    for m in ms:
        for de in(-.06,.05):
            f=hz(m+de);
            for h in range(1,7):o+=(np.sin(2*np.pi*f*h*t+rng.random()*6)/h**1.6).astype(np.float32)
    return fil(o*(1+.15*np.sin(2*np.pi*.23*t)),'low',br)*env(n,1.6,2.0)/len(ms)
def caja(m,d=2.6):
    n=int(d*SR);t=np.arange(n)/SR;f=hz(m);return ((np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*6)+.18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14))*np.exp(-t*2.1)*np.minimum(1,t*300)).astype(np.float32)
def golpe(f=55,d=1.2,k=5):
    n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*18))/18*3))*np.exp(-t*k)).astype(np.float32)
def ruido(d,f,t='band'):return fil(rng.standard_normal(int(d*SR)).astype(np.float32),t,f)
mus=np.zeros(N,np.float32);fx=np.zeros(N,np.float32);amb=np.zeros(N,np.float32)
# --- musica por actos: (inicio, acordes, dur acorde, brillo, vol, motivo)
Am,F_,C_,G_,Dm,E_=[57,60,64],[53,57,60],[48,55,64],[55,59,62],[50,57,65],[52,56,59]
S_=[(0,[[45,52,57],[44,52,56]],4,500,.8,None),(TS[15]-.3,[Am,F_],2.6,1300,1.1,[76,81,83,84,81,76]),
('lunes',[C_,G_,Am,F_],5,1300,.75,[72,76,79,76,84,79,76,74]),(at('lunes',8),[Am,F_,Dm,E_],5.5,900,.7,[76,72,69,71]),
('hola',[Am,F_,Am,E_],5.5,800,.7,None),(at('hola',5),[F_,G_,Am,Am],4.5,1400,.85,[81,84,88,84]),
('martes',[Am,Dm,F_,E_],5,900,.7,[69,72,76,72]),(at('martes',5,'rozó'),[[45,52,60],[41,53,57]],6,600,.6,None),
('miercoles',[C_,Am,F_,G_],5,1100,.75,[79,76,72,76]),(at('miercoles',5),[Dm,Am,E_,E_],5,800,.75,None),
('jueves',[Am,Dm,Am,E_],6,700,.65,None),(at('jueves',3),[Dm,F_,Am,E_],5,900,.8,[74,69,72,68]),(at('jueves',9),[Am,F_,C_,E_],5,900,.7,[76,72,69]),
('viernes',[[45,52,57],[41,48,56],[45,52,60],[44,52,59]],4,700,.95,None),(at('viernes',9),[[45,52,57]],6,400,.6,None),(at('viernes',13),[F_,G_,Am,G_],3.5,1600,1.1,None),
(at('climax',2,'apagó'),[[33,45,52]],5,350,.8,None),(at('climax',5),[Am,F_,C_,G_],3.6,1500,1.05,[81,84,88,84,79,76]),(at('climax',9),[[40,52,56]],4.5,500,.7,None),(at('climax',10),[F_,G_,C_,C_],3.8,1900,1.2,[84,88,91,88]),
('amanecer',[C_,G_,Am,F_],5,1700,1.0,[72,76,79,84,83,79]),('treinta',[C_,Am,F_,G_],5.5,1000,.7,[79,76,72]),(at('treinta',4),[Am,F_,Dm,E_],5,1000,.8,[81,84,76]),(at('treinta',6),[F_,G_,C_,Am],5,1500,.95,[84,88,91,88]),
(at('treinta',10),[[45,52,56],[44,51,57]],5,600,.85,None),(fin('treinta',13)-.5,[[33,45,51,57]],5,1400,1.2,None),('cierre',[Am,F_,C_,G_],4.5,1300,.9,[76,81,84,81])]
S_=[((at(a,0)-.4) if isinstance(a,str) else a,*r) for a,*r in S_];S_.sort(key=lambda q:q[0])
for i,(t0,ch,d,br,v,mo) in enumerate(S_):
    t1=S_[i+1][0] if i+1<len(S_) else TOT-.5;t=t0;j=0
    while t<t1-.4:
        dd=min(d,t1-t);put(mus,pad(ch[j%len(ch)],dd+1.6,br),t,.16*v);put(mus,pad([ch[j%len(ch)][0]-12],dd+1.6,260),t,.15*v)
        if mo:
            st=d/4
            for k in range(4):
                if t+k*st<t1-.3 and not(k==3 and j%2):put(mus,caja(mo[(j*4+k)%len(mo)]),t+k*st,.085*v)
        t+=d;j+=1
# pulso de tension
def latido(a,b,per,g):
    t=a
    while t<b:put(fx,golpe(52,.5,9),t,g);put(fx,golpe(48,.5,10),t+.22,g*.7);t+=per
latido(.2,at('frio',6),1.0,.30);latido(at('viernes',4),at('viernes',7),.95,.30);latido(at('viernes',7),at('viernes',9),.7,.42);latido(at('viernes',10,'menos'),at('viernes',13),1.0,.35);latido(at('climax',9),at('climax',10),.8,.4);latido(at('treinta',12),fin('treinta',13)+2.5,.9,.35)
# --- ambiente
mar_=ruido(TOT+.1,[120,1100])[:N];tt=np.arange(N)/SR;mar_*=(.55+.45*np.sin(2*np.pi*tt/7.3)*np.sin(2*np.pi*tt/11.1+1)).astype(np.float32)
def zona(a,b,f=.6):return np.clip(np.minimum((tt-a)/f,(b-tt)/f),0,1).astype(np.float32)
amb+=mar_*.045
ll=ruido(TOT+.1,[900,7000])[:N];vi=ruido(TOT+.1,[180,520])[:N]*(.5+.5*np.sin(2*np.pi*tt/5.1)*np.sin(2*np.pi*tt/3.3)).astype(np.float32)
Z=zona(0,at('frio',6,'volver'))+zona(at('viernes',0)-.2,at('amanecer',0));Z+=.6*zona(at('treinta',8),at('treinta',8,'también'));amb+=(ll*.032+vi*.10+mar_*.07)*Z
for a,b in((at('martes',1),at('martes',4)),(at('jueves',2,'Él'),at('jueves',7)),(at('viernes',12),at('viernes',13))):amb+=vi*.05*zona(a,b)
# --- morse: haz de luz como tono suave
for q,a,b in MO:
    d=b-a+.03;n=int(d*SR);t=np.arange(n)/SR;f={'N':660,'L':523.25,'B':587.3,'S':392}[q];x=((np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t))*env(n,.006,.02)).astype(np.float32);put(fx,x,a,.050 if q!='S' else .07)
# --- truenos
for t in RAY:put(fx,fil(rng.standard_normal(int(3.2*SR)).astype(np.float32)*np.exp(-np.arange(int(3.2*SR))/SR*1.5)*np.minimum(1,np.arange(int(3.2*SR))/SR*14),'low',170),t+.12,1.0)
def madera(t,g=.5):put(fx,golpe(130,.25,26)+ruido(.25,[300,1400])*np.exp(-np.arange(int(.25*SR))/SR*50),t,g)
for t0 in(at('frio',4),at('frio',4,'grita')+.6,at('viernes',6,'golpeaba'),at('viernes',6,'¡No')+.9):
    for k in range(3):madera(t0+k*.2,.6)
for k in range(3):madera(at('miercoles',4,'madera')+.3+k*.5,.45)
# taza rota
tb=TS[64]+.42
for k in range(26):
    f=2200+rng.random()*5200;n=int(.5*SR);t=np.arange(n)/SR;put(fx,(np.sin(2*np.pi*f*t)*np.exp(-t*(14+20*rng.random()))).astype(np.float32),tb+rng.random()**2*.45,.07)
put(fx,ruido(.2,[2000,9000])*np.exp(-np.arange(int(.2*SR))/SR*30),tb,.7);madera(tb,.6)
# reloj
def tic(a,b,g=.16):
    t=a;k=0
    while t<b:put(fx,ruido(.03,[2500 if k%2 else 3400,8000])*np.exp(-np.arange(int(.03*SR))/SR*220),t,g*3);t+=.5;k+=1
tic(at('miercoles',7),at('miercoles',9)+2);tic(at('jueves',0),at('jueves',1),.09);tic(at('amanecer',3),at('amanecer',3,'Para'),.12);tic(at('viernes',7),at('viernes',9),.12)
def sube(t,d=1.6,g=.25):
    n=int(d*SR);x=ruido(d,[400,3500])*np.linspace(0,1,n)**3;put(fx,x.astype(np.float32),t-d,g)
def bum(t,g=.8):put(fx,golpe(44,2.4,2.2),t,g);put(fx,ruido(.4,[60,900])*np.exp(-np.arange(int(.4*SR))/SR*12),t,g*.6)
for t in(TS[15],at('hola',4,'cristal'),fin('hola',10)+.45,at('viernes',13)+.1,at('viernes',14)+.1,at('climax',2,'apagó'),at('treinta',10,'cristal'),fin('treinta',13)+.2):sube(t);bum(t,.75)
bum(fin('treinta',13)+2.75,1.0)
for i in range(3):bum(at('treinta',7,'¡No',i),.4)
# apagon: motor que muere
n=int(1.6*SR);t=np.arange(n)/SR;put(fx,(np.sin(2*np.pi*(180*t-50*t*t))*np.exp(-t*2)).astype(np.float32),at('climax',2,'apagó'),.16)
for t in(at('climax',10),at('amanecer',0)):  # sirena del barco
    n=int(1.8*SR);u=np.arange(n)/SR;put(fx,fil(sum(np.sin(2*np.pi*f*u)/(1+k*.4) for k,f in enumerate((147,185,294,441))).astype(np.float32),'low',900)*env(n,.12,.7),t,.07)
# gaviotas
for a,b in((at('miercoles',3,'Al'),at('miercoles',5)),(at('amanecer',0),at('amanecer',5))):
    for k in range(6):
        d=.32;n=int(d*SR);u=np.arange(n)/SR;f=1500+500*np.sin(np.pi*u/d)-300*u/d;put(fx,(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/d)).astype(np.float32),a+rng.random()*(b-a),.022)
# reverb
n=int(2.4*SR);ir=(rng.standard_normal(n)*np.exp(-np.arange(n)/SR*2.6)).astype(np.float32);ir=fil(ir,'low',3800);ir/=np.sqrt((ir**2).sum())
st=[]
vo,_=sf.read('vo/voz.wav',dtype='float32');vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];vo=fil(vo,'high',75);rms=np.sqrt((vo[np.abs(vo)>.01]**2).mean());vo*=.13/rms
from scipy.ndimage import uniform_filter1d as uf;e=np.sqrt(np.maximum(0,uf(vo.astype(np.float64)**2,2205)));w=uf((e>.012).astype(np.float64),13230);duck=(1-.76*np.clip(w,0,1)).astype(np.float32)
for c in range(2):
    r=np.roll(ir,c*311)*(1 if c else 1);wet=fftconvolve(mus*.8+fx*.35,r)[:N].astype(np.float32);a=np.roll(amb,c*1700)
    st.append(((mus*.62+fx*.8+wet*.26)*duck+a*(.35+.65*duck)+vo).astype(np.float32))
x=np.stack(st,1);x[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))[:,None];print('pico',np.abs(x).max(),'rms voz',np.sqrt((vo**2).mean()),'rms fondo',np.sqrt((((x[:,0]-vo))**2).mean()))
x=np.where(np.abs(x)>.6,np.sign(x)*(.6+.35*np.tanh((np.abs(x)-.6)/.35)),x);sf.write(sys.argv[1],x,SR)
bg=x[:,0]*1.0-vo;bp=fil(bg,'band',[250,4000]);vp=fil(vo,'band',[250,4000]);from planos import LN
q=[]
for (a,k),o in LN.items():
    i,j=int(o['t']*SR),int((o['t']+o['d'])*SR);q.append((round(20*np.log10(np.sqrt((vp[i:j]**2).mean())/np.sqrt((bp[i:j]**2).mean())),1),a,k,round(20*np.log10(np.sqrt((vo[i:j]**2).mean())/np.sqrt((bg[i:j]**2).mean())),1)))
q.sort();print('voz/fondo dB (peores):',q[:12],'mediana',q[len(q)//2])
