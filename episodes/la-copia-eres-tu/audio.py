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
# drone
for n,g in((33,.5),(40,.28),(45,.22),(48,.12)):
    for dt in(-.12,.1):m[:,0 if dt<0 else 1]+=g*.09*np.sin(2*np.pi*(f(n)+dt)*t+.6*np.sin(t*.31+n))*(.75+.25*np.sin(t*.4+n))
m*=np.interp(t,[0,3,ST[6],ST[11],ST[16],ST[17],t[-1]-1,t[-1]],[.5,.6,.9,1,1.35,.9,.7,0])[:,None]
# music box
seq=[69,76,72,76,71,76,68,76];ch=[0,0,-4,-4,-7,-7,-1,-1]
b=.5;k=0
while k*b<TJ['total']-1.5:
    x=tt(1.8);n=seq[k%8]+(ch[(k//8)%8] if k%8 in(0,2,4)else 0);p=f(n)
    y=(np.sin(2*np.pi*p*x)+.35*np.sin(2*np.pi*p*2.01*x)*np.exp(-x*5)+.12*np.sin(2*np.pi*p*5.4*x)*np.exp(-x*14))*np.exp(-x*3.2)
    tm=k*b
    if not(ST[16]-.2<tm<ST[17]):add(m,y,tm,.05*(.6 if k%2 else 1),.35*(-1)**k)
    k+=1
def drip():x=tt(.35);return np.sin(2*np.pi*(700*x+900*x*x*3))*np.exp(-x*16)
def thud(p=70,d=.4):x=tt(d);return np.sin(2*np.pi*(p*x+18*(1-np.exp(-x*20))/20*2))*np.exp(-x*11)
def whoosh(d=.35):x=tt(d);return lp(rng.normal(size=len(x)),1800)*np.sin(np.pi*x/d)**2
def boom():x=tt(2.2);return np.sin(2*np.pi*(38*x+30*(1-np.exp(-x*6))/6))*np.exp(-x*1.9)+.3*lp(rng.normal(size=len(x)),300)*np.exp(-x*5)
def scr(d):x=tt(d);return (lp(rng.normal(size=len(x)),5000)-lp(rng.normal(size=len(x)),1200))*(.4+.6*np.abs(np.sin(x*17)))*np.minimum(1,(d-x)*8)
def creak(d):
    x=tt(d);p=95+50*np.sin(x*2.2)+18*np.sin(x*9);ph=np.cumsum(p)/sr;y=((ph%1)<.08)*1.-.08;y=lp(y,2600)-lp(y,350);return y*np.sin(np.pi*x/d)**.6*(.6+.4*np.sin(x*23))
def rise(d):x=tt(d);return (lp(rng.normal(size=len(x)),900)+.25*np.sin(2*np.pi*(200*x+150*x*x/d)))*(x/d)**2.5
per=ST[1]/3.2
for i in range(3):add(fx,drip(),(i+1)*per-.35-.02 if i else per*1.45-.35,.38)
x=tt(1.3);add(fx,lp(rng.normal(size=len(x)),2600)*np.sin(np.pi*x/1.3)*(.7+.3*np.sin(x*60)),ST[1]+.4,.13)
for i in range(1,len(ST)-1):
    if i not in(4,8,16):add(fx,whoosh(),ST[i]-.15,.22)
add(fx,scr(1.5),ST[4]+.3,.13);add(fx,scr(1.3),ST[16],.17)
a=ST[3]
while a<ST[6]:add(fx,thud(58),a,.35);add(fx,thud(50),a+.2,.22);a+=.85
for i in range(6):add(fx,thud(85,.25)+.15*np.pad(whoosh(.08),(0,int(.25*sr)-int(.08*sr))),ST[6]+.1+i*.45,.4+.05*i,.5-i*.18)
add(fx,creak(1.0),ST[7],.35);add(fx,creak(2.4),ST[10]+.1,.6)
add(fx,boom(),ST[8]+.1,.4);add(fx,boom(),ST[11],.45);add(fx,boom(),ST[14],.35)
add(fx,rise(1.6),ST[16]-1.6,.45);add(fx,boom(),ST[16],.9)
a=ST[15]
while a<ST[17]:add(fx,thud(56),a,.45);add(fx,thud(48),a+.18,.3);a+=.62
env=lp(np.abs(v),4);env/=env.max();duck=1-.45*np.clip(env*2,0,1)
# voz de reverb corta
rv=np.zeros(N)
for d,g in((.031,.10),(.053,.08),(.089,.05)):k=int(d*sr);rv[k:]+=v[:-k]*g
mix=(m*1.15+fx*.55)*duck[:,None]+((v+rv)*.95)[:,None]
sf.write('mix.wav',mix/np.abs(mix).max()*.95,sr)
subprocess.run('ffmpeg -v error -y -i mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9" -ar 44100 -c:a aac -b:a 192k mix.m4a',shell=True,check=True)
