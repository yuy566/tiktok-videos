import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
import numpy as np, soundfile as sf, json
from scenes import T,E,ST,LN,TJ
import subprocess
sr=44100;N=int(TJ['total']*sr);rng=np.random.default_rng(3)
subprocess.run('ffmpeg -v error -y -i vo/vo.wav -ar 44100 -af "highpass=f=80,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2" vo/v44.wav',shell=True,check=True)
v,_=sf.read('vo/v44.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N]
m=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*sr)
    if i<0 or i>=N:return
    x=x[:N-i]*g;b[i:i+len(x),0]+=x*(1-max(0,pan));b[i:i+len(x),1]+=x*(1+min(0,pan))
tt=lambda d:np.arange(int(d*sr))/sr
def lp(x,f):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(q/f)**4),len(x))
f=lambda n:440*2**((n-69)/12)
t=np.arange(N)/sr
# base grave: tensa de noche, cálida en el recuerdo y por la mañana
for n,g in((33,.5),(40,.28),(45,.22),(48,.12)):
    for dt in(-.12,.1):m[:,0 if dt<0 else 1]+=g*.09*np.sin(2*np.pi*(f(n)+dt)*t+.6*np.sin(t*.31+n))*(.75+.25*np.sin(t*.4+n))
m*=np.interp(t,[0,ST[5],ST[9],ST[10],ST[12],ST[16],ST[17],ST[18],ST[19],ST[22],t[-1]-1,t[-1]],[.9,1,1.3,.9,.35,.35,1.3,.5,.3,.5,.7,0])[:,None]
# cuna: suave en el recuerdo (12-15) y la mañana; al inicio, notas sueltas
def bell(n,tm,g,pan):
    x=tt(1.8);p=f(n);add(m,(np.sin(2*np.pi*p*x)+.3*np.sin(2*np.pi*p*2.01*x)*np.exp(-x*5)+.1*np.sin(2*np.pi*p*5.4*x)*np.exp(-x*14))*np.exp(-x*3),tm,g,pan)
cu=[72,76,79,76,77,81,79,76,74,77,81,77,79,76,74,72]
for a,b in((ST[12],ST[16]-.2),(ST[19],ST[21]-.1)):
    k=0
    while a+k*.44<b:bell(cu[k%16],a+k*.44,.055,.3*(-1)**k);k+=1
no=[69,68,64,65];k=0
while ST[4]+k*1.1<ST[9]-.3:bell(no[k%4],ST[4]+k*1.1,.045,.35*(-1)**k);k+=1
def drip():x=tt(.35);return np.sin(2*np.pi*(700*x+900*x*x*3))*np.exp(-x*16)
def thud(p=70,d=.4):x=tt(d);return np.sin(2*np.pi*(p*x+18*(1-np.exp(-x*20))/20*2))*np.exp(-x*11)
def whoosh(d=.35):x=tt(d);return lp(rng.normal(size=len(x)),1800)*np.sin(np.pi*x/d)**2
def boom():x=tt(2.2);return np.sin(2*np.pi*(38*x+30*(1-np.exp(-x*6))/6))*np.exp(-x*1.9)+.3*lp(rng.normal(size=len(x)),300)*np.exp(-x*5)
def scr(d):x=tt(d);return (lp(rng.normal(size=len(x)),5000)-lp(rng.normal(size=len(x)),1200))*(.4+.6*np.abs(np.sin(x*17)))*np.minimum(1,(d-x)*8)
def creak(d):
    x=tt(d);p=95+50*np.sin(x*2.2)+18*np.sin(x*9);ph=np.cumsum(p)/sr;y=((ph%1)<.08)*1.-.08;y=lp(y,2600)-lp(y,350);return y*np.sin(np.pi*x/d)**.6*(.6+.4*np.sin(x*23))
def rise(d):x=tt(d);return (lp(rng.normal(size=len(x)),900)+.25*np.sin(2*np.pi*(200*x+150*x*x/d)))*(x/d)**2.5

def splash(d):x=tt(d);return (lp(rng.normal(size=len(x)),1500)-lp(rng.normal(size=len(x)),300))*(.6+.4*np.sin(x*38+3*np.sin(x*11)))*np.sin(np.pi*x/d)**.5
def ting():x=tt(1.2);return (np.sin(2*np.pi*2350*x)+.6*np.sin(2*np.pi*3710*x))*np.exp(-x*7)
def crunch():x=tt(.22);return (lp(rng.normal(size=len(x)),3500)-lp(rng.normal(size=len(x)),700))*np.exp(-x*17)
def knock():x=tt(.18);return (np.sin(2*np.pi*165*x)+.5*np.sin(2*np.pi*310*x)+.3*lp(rng.normal(size=len(x)),1500))*np.exp(-x*34)
def click():x=tt(.09);return (np.sin(2*np.pi*1900*x)+rng.normal(size=len(x))*.5)*np.exp(-x*70)
def roar(d):
    x=tt(d);p=78+26*np.sin(np.pi*x/d)+6*np.sin(x*41);ph=np.cumsum(p)/sr;y=((ph%1)*2-1)*(.6+.4*np.sin(2*np.pi*27*x))+.7*rng.normal(size=len(x))*(.5+.5*np.sin(2*np.pi*27*x))
    return (lp(y,1100)-lp(y,60)*.6)*np.minimum(1,x*14)*np.minimum(1,(d-x)*2.2)
add(fx,boom(),.0,.5);add(fx,crunch(),.03,.5)
for i in range(1,len(ST)-1):
    if i not in(9,17,18,22):add(fx,whoosh(),ST[i]-.15,.18)
add(fx,boom(),ST[0]+1.15,.4);add(fx,rise(.5),ST[1],.3)
for a in(ST[2],ST[6]):
    for q in(0,.22):add(fx,knock(),a+q-.12,.5)
add(fx,crunch(),ST[3]+1.0,.6);add(fx,boom(),T(4)+.45,.5)
add(fx,rise(1.2),T(6)-.5,.25);add(fx,boom(),T(6)+1.1,.6)
add(fx,boom(),ST[7],.7);add(fx,creak(2.2),ST[7]+.3,.10)
add(fx,creak(1.7),ST[8]+.2,.35)
for q in(.3,.62,.95,1.2):add(fx,click(),ST[8]+q,.3)
add(fx,rise(.9),ST[9]-.4,.4);add(fx,boom(),ST[9]+.5,.7);add(fx,scr(.9),ST[9]+.5,.16)
add(fx,boom(),ST[10]+1.0,.45);add(fx,ting(),ST[11]+1.3,.06);add(fx,ting(),ST[12]+.5,.04)
a=ST[1]
while a<ST[4]:add(fx,thud(56),a,.34);add(fx,thud(48),a+.17,.22);a+=.6
a=ST[8]
while a<ST[11]:add(fx,thud(56),a,.38);add(fx,thud(48),a+.17,.25);a+=.62
for q in np.arange(ST[16]+.3,ST[17]-.2,.23):add(fx,click(),q,.16,.4)
add(fx,rise(1.6),ST[17]+.4,.25);add(fx,boom(),ST[17]+2.0,.8);add(fx,roar(1.4),ST[17]+2.0,1.0)
for q in(0,.24,.48):add(fx,knock(),ST[19]+.95+q,.5)
for q in np.arange(ST[21]+.1,ST[22],.21):add(fx,thud(95,.2),q,.35)
add(fx,crunch(),ST[22]+.6,.7);add(fx,boom(),ST[22]+.6,.65);add(fx,boom(),ST[23],.4)
env=lp(np.abs(v),4);env/=env.max();duck=1-.45*np.clip(env*2,0,1)
# voz de reverb corta
rv=np.zeros(N)
for d,g in((.031,.10),(.053,.08),(.089,.05)):k=int(d*sr);rv[k:]+=v[:-k]*g
mix=(m*1.15+fx*.55)*duck[:,None]+((v+rv)*.95)[:,None]
sf.write('mix.wav',mix/np.abs(mix).max()*.95,sr)
subprocess.run('ffmpeg -v error -y -i mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9" -ar 44100 -c:a aac -b:a 192k mix.m4a',shell=True,check=True)
