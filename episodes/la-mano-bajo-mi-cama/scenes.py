import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
from draw import *
import json
TJ=json.load(open('vo/t.json'));LN=TJ['lines'];T=lambda i:LN[i]['t'];E=lambda i:LN[i]['t']+LN[i]['d']
def P(c,s,z=1,dx=0,dy=0):
    c.save();c.translate(W/2+dx,H/2+dy);c.scale(z,z);c.translate(-W/2,-H/2);c.set_source_surface(s,0,0);c.get_source().set_filter(C.FILTER_BILINEAR);c.get_source().set_extend(C.EXTEND_PAD);c.paint();c.restore()
def cam(c,z,cx=W/2,cy=H/2,dx=0,dy=0):c.translate(W/2+dx,H/2+dy);c.scale(z,z);c.translate(-cx,-cy)
def lmap(base,lights=(),vig=.45):
    y,x=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4
    m=np.ones((H//4,W//4,3),np.float32)*np.array(base,np.float32)
    for lx,ly,r,col in lights:m+=np.exp(-((x-lx)**2+(y-ly)**2)/(r*r))[...,None]*np.array(col,np.float32)
    d=((x-W/2)/(W*.75))**2+((y-H/2)/(H*.62))**2;m*=(1-vig*np.clip(d,0,1.4)/1.4)[...,None]
    return cv2.resize((np.clip(m,0,1)*255).astype(np.uint8)[...,::-1].copy(),(W,H))
BG={};MAPS={}
def bg(n,f):
    if n not in BG:BG[n]=f()
    return BG[n]
def mp(n,*a,**k):
    if n not in MAPS:MAPS[n]=lmap(*a,**k)
    return MAPS[n]
def blink(t,p=2.7):x=(t+.9)%p;return 1 if x>.16 else abs(x-.08)/.08
def full(c,col):c.set_source_rgba(*(hx(col) if isinstance(col,str) else col));c.paint()
NS,NO,HR='#d39a6c','#ad744b','#2b1c24';PJ,PJ2='#7fc7b4','#5fa896';FU,FU2,FU3='#7a5590','#5d3f72','#e9d7c3'
# ---------- Nina: dos moños, pijama menta con nubes ----------
def cloud(c,x,y,s,a=.9):
    for dx,dy,r in((-14,2,11),(0,-5,15),(15,2,11)):ell(c,x+dx*s,y+dy*s,r*s,r*s*.85,hx('#f4fffb',a))
def mou(c,m):
    if m=='flat':line(c,[(-13,76),(13,76)],6,'#7a2c30')
    elif m=='o':ell(c,0,78,12,15,'#6a1d28')
    elif m=='scream':ell(c,0,82,30,34,'#5c1622');ell(c,0,100,18,12,'#d9626a');rr(c,-18,52,36,10,4,'#ffffff')
    elif m=='smile':line(c,[(-26,68),(0,94),(26,68)],7,'#7a2c30')
    elif m=='grin':
        c.new_path();c.arc(0,68,28,0,math.pi);c.close_path();c.set_source_rgba(*hx('#6a1d28'));c.fill();rr(c,-22,68,44,9,3,'#ffffff')
    elif m=='sad':line(c,[(-15,82),(0,69),(15,82)],6,'#7a2c30')
def nhead(c,lx=0,ly=0,op=1,brow=0,mouth='flat',tear=0,small=0):
    for q in(-1,1):
        for i in range(4):ell(c,q*(122+i*5),64+i*36,27-i*2,25,HR,q*.5);line(c,[(q*(110+i*5),58+i*36),(q*(128+i*5),70+i*36)],4,hx('#7a5a68',.8))
        ell(c,q*140,200,17,11,'#ff8f6b');ell(c,q*142,218,15,20,HR)
    ell(c,0,-6,122,118,HR);ell(c,-108,34,17,22,NS);ell(c,108,34,17,22,NS);ell(c,0,22,107,94,NS)
    c.move_to(-112,18);c.curve_to(-116,-140,116,-140,112,18);c.curve_to(92,-22,58,-50,0,-56);c.curve_to(-58,-50,-92,-22,-112,18);c.close_path();c.set_source_rgba(*hx(HR));c.fill()
    line(c,[(0,-58),(0,-120)],5,hx('#5a3f4c',.9));line(c,[(-72,-78),(-46,-98),(-18,-106)],8,hx('#ffffff',.18))
    for q in(-1,1):ell(c,q*68,52,21,13,hx('#e8705c',.45))
    eye(c,-42,26,lx,ly,op,28,-1,'#4a2b1c');eye(c,42,26,lx,ly,op,28,1,'#4a2b1c');b=brow*11
    line(c,[(-66,-17-b),(-26,-17+b)],8,HR);line(c,[(66,-17-b),(26,-17+b)],8,HR);ell(c,0,50,8,6,NO)
    if tear:
        for q in(-1,1):ell(c,q*50,62+(tear%1)*46,7,11,hx('#c5e6ff',.95*(1-tear%1*.5)))
    mou(c,mouth)
def nbody(c,la=None,ra=None):
    c.move_to(-56,98);c.curve_to(-78,120,-84,230,-88,310);c.line_to(88,310);c.curve_to(84,230,78,120,56,98);c.close_path();c.set_source_rgba(*hx(PJ));c.fill()
    for x,y,s in((-34,160,.9),(36,204,1),(-30,262,1.05)):cloud(c,x,y,s)
    poly(c,[(-40,100),(0,140),(0,104)],'#f4fffb');poly(c,[(40,100),(0,140),(0,104)],'#f4fffb')
    for p in(la or[(-64,138),(-106,206),(-88,276)],ra or[(64,138),(106,206),(88,276)]):
        line(c,p,44,PJ2);ell(c,p[-1][0],p[-1][1],23,23,NS)
def nina(c,x,y,s,la=None,ra=None,bob=0,legs=0,**k):
    c.save();c.translate(x,y);c.scale(s,s)
    if legs:
        for q in(-1,1):line(c,[(q*34,300),(q*(34+legs*10),392)],44,PJ2);ell(c,q*(38+legs*10),420,34,18,NS)
    nbody(c,la,ra);c.translate(0,bob);nhead(c,**k);c.restore()
# ---------- el monstruo ----------
def fur(c,x,y,rx,ry,col,n=34,amp=.07,seed=1,rot=0):
    r=random.Random(seed);c.save();c.translate(x,y);c.rotate(rot);c.new_path()
    for i in range(n*2):
        a=i*math.pi/n;k=1+amp*(1+r.random()*.6) if i%2 else 1-amp*.2;c.line_to(rx*k*math.cos(a),ry*k*math.sin(a))
    c.close_path();c.restore();c.set_source_rgba(*(hx(col) if isinstance(col,str) else col));c.fill()
def furarm(c,p,w,col=FU):
    n=16;q=[]
    x0,y0=p[0];x1,y1=p[1];x2,y2=p[2]
    for i in range(n+1):
        a=i/n;q.append(((1-a)**2*x0+2*a*(1-a)*x1+a*a*x2,(1-a)**2*y0+2*a*(1-a)*y1+a*a*y2))
    for i,(x,y) in enumerate(q):fur(c,x,y,w/2,w/2,col,11,.13,i)
    return q
def bracelet(c,x,y,r,rot=0,sq=.42):
    cols=['#ff6b5e','#ffd35c','#5fc9e8','#8ee07a','#ff9ed0']
    c.save();c.translate(x,y);c.rotate(rot)
    for i in range(9):
        a=math.pi*(i/8);ell(c,-r*math.cos(a),r*sq*math.sin(a),r*.17,r*.17,cols[i%5]);ell(c,-r*math.cos(a)-r*.04,r*sq*math.sin(a)-r*.05,r*.05,r*.05,hx('#ffffff',.7))
    c.restore()
def mhead(c,lx=0,ly=0,op=1,mouth='smile',brow=0,seed=3):
    for q in(-1,1):
        c.save();c.translate(q*138,-104);c.rotate(-q*.62);fur(c,0,96,46,138,FU2,22,.08,5);ell(c,0,110,22,92,'#c98fa8');c.restore()
    fur(c,0,0,190,166,FU,46,.06,seed);ell(c,0,62,112,72,FU3)
    for q in(-1,1):
        ell(c,q*74,-28,47,50,FU2);eye(c,q*74,-28,lx,ly,op,40,q,'#d98a1f')
        if op>.3:ell(c,q*74+lx*17,-28+ly*17,11,13,'#23131b')
        line(c,[(q*118,-98-brow*14),(q*40,-92+brow*14)],13,'#45295a')
    ell(c,0,30,24,16,'#e0788e');ell(c,-6,25,7,4,hx('#ffffff',.6))
    if mouth=='smile':line(c,[(-44,72),(0,106),(44,72)],8,'#5d2f45');rr(c,14,84,20,20,6,'#ffffff')
    elif mouth=='sad':line(c,[(-32,98),(0,76),(32,98)],8,'#5d2f45');rr(c,12,84,18,18,6,'#ffffff')
    elif mouth=='roar':
        ell(c,0,104,92,66,'#4a1429');ell(c,0,142,54,24,'#d9626a')
        for x in(-56,-20,20,56):rr(c,x-13,46+abs(x)*.16,26,26,9,'#ffffff')
def mbody(c,s=1):
    fur(c,0,330,220,250,FU,44,.05,8);ell(c,0,360,130,180,FU3)
def monster(c,x,y,s,la=None,ra=None,bob=0,body=1,brace=1,**k):
    c.save();c.translate(x,y);c.scale(s,s)
    if body:mbody(c)
    c.save();c.translate(0,bob);mhead(c,**k);c.restore()
    for p,b in((la,0),(ra,brace)):
        if p:
            q=furarm(c,p,78);x2,y2=q[-1];fur(c,x2,y2,50,46,FU,14,.08,4)
            for a in(-.7,0,.7):ell(c,x2+math.sin(a)*46,y2+math.cos(a)*34,20,26,FU2,-a)
            if b:bracelet(c,q[-4][0],q[-4][1],48,.2)
    c.restore()
# ---------- la sombra ----------
def shade(c,x,y,s,t,arm=0):
    c.save();c.translate(x,y);c.scale(s,s);K='#0b0913'
    c.move_to(-70,30);c.curve_to(-150,200,-110,700,-60,1150)
    for i in range(7):c.line_to(-60+i*20,1150+(70 if i%2 else 10)+16*math.sin(t*3+i))
    c.curve_to(110,700,150,200,70,30);c.close_path();c.set_source_rgba(*hx(K));c.fill()
    ell(c,0,-20,78,120,K)
    for q in(-1,1):
        line(c,[(q*80,150),(q*190,420),(q*130,760)],30,K)
        for a in range(4):line(c,[(q*130,750),(q*(118+a*22),850),(q*(100+a*26),960+18*math.sin(t*4+a))],11,K)
        ell(c,q*28,-40,9,9,'#f6f2ff');ell(c,q*28,-40,20,20,hx('#f6f2ff',.18))
    c.restore()
def longhand(c,x,y,s,t,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);K='#0b0913';R='#4a4170'
    for o,col in((10,R),(0,K)):
        line(c,[(700,-60),(360,-90),(60,-10)],74+o,col);ell(c,20,0,72+o/2,48+o/2,col)
        for i in range(4):
            w=10*math.sin(t*7+i*1.3);yy=-34+i*24;line(c,[(0,yy*.6),(-150,yy-70+w)],24+o,col);line(c,[(-150,yy-70+w),(-330-(i%2)*36,yy+26+w)],19+o,col)
    c.restore()
# ---------- decorados ----------
def wall(day=0,bl=9,win=1):
    s,c=new();full(c,'#e8b98f' if day else'#8486c6')
    for i in range(9):
        for j in range(10):
            x=i*140+(j%2)*70;y=60+j*132;star(c,x,y,13,hx('#ffffff',.26))
    if win:
        rr(c,640,250,360,460,20,'#f3ecff');rr(c,664,274,312,412,8,'#9fd8f2' if day else'#1d2350')
        if day:ell(c,880,400,62,62,'#fff0a8');cloud(c,770,540,4)
        else:
            ell(c,870,400,66,66,'#fbf3cf');ell(c,896,384,58,58,'#1d2350')
            for x,y in((710,330),(760,470),(930,600),(720,620),(820,560)):star(c,x,y,9,'#ffffff')
        line(c,[(820,274),(820,686)],12,'#f3ecff');line(c,[(664,480),(976,480)],12,'#f3ecff')
        for q,x in((1,610),(-1,1030)):poly(c,[(x,230),(x+q*96,230),(x+q*36,760),(x-q*6,760)],'#e3795f')
        line(c,[(580,228),(1060,228)],16,'#5b3f63')
    rr(c,70,560,380,26,8,'#6b4a72')
    for x,w,h,k in((96,52,120,'#e3795f'),(152,40,150,'#f0c04f'),(198,46,104,'#58b7a5')):rr(c,x,560-h,w,h,8,k)
    ell(c,340,516,40,42,'#e6d2b0');ell(c,340,462,34,32,'#e6d2b0');ell(c,316,436,12,12,'#e6d2b0');ell(c,364,436,12,12,'#e6d2b0');ell(c,330,460,4,4,'#33202a');ell(c,350,460,4,4,'#33202a')
    p=[(i*120-20,120+46*math.sin((i%3)/3*math.pi+.5)) for i in range(11)]
    for a,b in zip(p,p[1:]):line(c,[a,b],4,'#4a4270')
    for i,(x,y) in enumerate(p):ell(c,x,y+16,12,17,['#ffd777','#ff9d86','#9be8d6'][i%3])
    c.rectangle(0,1240,W,24);c.set_source_rgba(*hx('#f3ecff'));c.fill();c.rectangle(0,1264,W,660);c.set_source_rgba(*hx('#b07a55' if day else'#6d5688'));c.fill()
    for i in range(6):line(c,[(0,1310+i*110),(W,1310+i*110)],4,hx('#3a2c52',.45))
    return blur(s,bl) if bl else s
def nw(c,z=1.05,dx=0,dy=0,day=0):P(c,bg('w%d'%day,lambda:wall(day)),z,dx,dy)
def bed(c,front=1):
    rr(c,-90,560,120,760,30,'#a9647b');ell(c,-20,560,46,46,'#a9647b')
    c.rectangle(-60,900,1300,560);c.set_source_rgba(*hx('#0e0a19'));c.fill()
    grad(c,0,1380,0,1500,[(0,hx('#0e0a19',0)),(1,hx('#4a3a66',.8))]);c.rectangle(-60,1380,1300,120);c.fill()
    rr(c,-60,820,1300,170,40,'#ffd9a0')
    c.move_to(-60,800)
    c.line_to(1240,800);c.line_to(1240,1000)
    for i in range(13,-1,-1):x=-60+i*100;c.curve_to(x+80,1050,x+20,1050,x,1000)
    c.close_path();c.set_source_rgba(*hx('#e3795f'));c.fill_preserve();c.save();c.clip()
    for i in range(14):
        for j in range(3):star(c,-20+i*96+(j%2)*48,846+j*70,17,hx('#ffd9a0',.75))
    c.restore();rr(c,-60,790,1300,34,16,'#f7a58e')
def fingers(c,x,y,s,sq=1):
    for i in range(4):
        yy=-54+i*36;line(c,[(58,yy+6),(-6,yy-6*sq),(-62,yy+12)],38,FU2);line(c,[(56,yy+3),(-6,yy-9*sq),(-58,yy+9)],28,FU);ell(c,-64,yy+12,16,14,'#e9d7c3')
def leg(c,x,y0,x1,y1):
    line(c,[(x,y0),(x1,y1-130)],92,PJ2);ell(c,x1,y1-118,50,22,'#f4fffb');line(c,[(x1,y1-110),(x1,y1-8)],54,NS);ell(c,x1-14,y1+10,50,27,NS)
    for i in range(4):ell(c,x1-52+i*15,y1+20,9,9,NS);
    line(c,[(x1-30,y1+30),(x1+20,y1+32)],4,hx(NO,.8))
def grabbed(c,t,pull=0,shake=0,day=0,face=None,reach=1,bz=0):
    """cama, Nina sentada, mano peluda en el tobillo"""
    bed(c);sx=math.sin(t*41)*shake;y=520+pull
    leg(c,400,850+pull,360+sx,1200+pull*.4)
    ax,ay=585+sx+(1-reach)*420,1110+pull*.4+(1-reach)*160
    furarm(c,[(1120,1420),(860,1330),(ax+46,ay+6)],150)
    fur(c,ax+30,ay,88,84,FU,18,.09,3);bracelet(c,ax+152,ay+88,76,-.95,.35) if bz else None
    leg(c,520,850+pull,ax-10*reach if reach>.9 else 545,1205+pull*.4)
    c.save();c.translate(ax,ay)
    if reach>.9:fingers(c,0,0,1)
    c.restore()
    nina(c,450,y,1.38,**(face or{}))
def door(c,x,y,s,day=0,light=1,knob=0,op=0):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-260,-460,520,940,16,'#f3ecff');rr(c,-226,-426,452,906,8,'#2c2748' if op else'#fff1b8')
    c.save();c.scale(1-op*.6,1) if op else None
    if op:c.translate(-op*140,0)

    rr(c,-226,-426,452,890,8,'#b5705d');
    for yy,h in((-380,330),(10,390)):
        for xx in(-186,14):rr(c,xx,yy,172,h,12,'#9c5b4b');rr(c,xx+12,yy+12,148,h-24,8,'#a96655')
    c.save();c.translate(176,0);ell(c,0,0,32,32,'#d9a441');c.rotate(knob);line(c,[(0,0),(-74,0)],22,'#f2c766');c.restore()
    poly(c,[(-90,-270),(90,-270),(90,-170),(-90,-170)],'#7fc7b4');text(c,'NINA',0,-202,56,'#ffffff')
    c.restore()
    if light:rr(c,-226,466,452,14,4,'#fff6cf')
    c.restore()
def glow(c,x,y,rx,ry,col,a):
    c.save();c.translate(x,y);c.scale(rx,ry);rad(c,0,0,1,[(0,hx(col,a)),(1,hx(col,0))]);c.rectangle(-1,-1,2,2);c.fill();c.restore()
NB=(.50,.52,.80);FL=(.44,.38,.26)
def nm(n='n',x=450,y=650,r=560,vig=.6):return mp(n,NB,[(x,y,r,FL)],vig)
def kick(u,a=26,k=9):return a*math.exp(-u*k)*math.sin(u*60)
# ---------- escenas ----------
def s_grab(c,u,d,t):
    nw(c,1.08);z=ss((u-1.15)/.35);cam(c,1.0+.03*u+.17*z,540-20*z,960+20*z,kick(max(0,u-1.15),16) if u>1.15 else 0)
    grabbed(c,t,shake=5,face=dict(lx=.35,ly=.95,op=1.12,brow=-.9,mouth='o',bob=math.sin(t*30)*2,la=[(-64,138),(-120,190),(-60,250)],ra=[(64,138),(116,170),(70,110)]))
    return nm('g',500,800,640),None
def s_scream(c,u,d,t):
    nw(c,1.3,-60);k=back(u/.25);cam(c,.9+.2*k+.08*u,540,860,kick(u));nina(c,540,790,2.6,lx=0,ly=-.1,op=1.15,brow=-.9,mouth='o' if u<.62 else'scream',bob=math.sin(t*40)*3,la=[(-64,138),(-110,170),(-100,90)],ra=[(64,138),(110,170),(100,90)])
    return nm('s',540,820,560),None
def s_door(c,u,d,t):
    P(c,bg('wd',lambda:wall(0,9,0)),1.0);cam(c,1.02+.1*u/d,540,980,3*math.sin(t*50)*(u<1.6));door(c,540,790,1.06)
    def post(c):cam(c,1.02+.1*u/d,540,980);glow(c,540,1300,520,150,'#ffe9a0',.55+.1*math.sin(t*9))
    return mp('d',(.42,.44,.72),[(540,1230,420,(.5,.42,.22))],vig=.7),post
def s_tight(c,u,d,t):
    nw(c,1.4);cam(c,2.1+.12*u/d,570,1235,kick(max(0,u-1),14) if u>1 else 0);grabbed(c,t,shake=9 if .3<u<1.7 else 2,face=dict(ly=1))
    return nm('t',540,900,640),None
def s_photo(c,u,d,t):
    P(c,bg('wd',lambda:wall(0,9,0)),1.3,0,-100);z=ss((u-.5)/.5);cam(c,1.02+.2*z,540,860+60*z)
    rr(c,-40,1240,1200,90,16,'#8a5a78');rr(c,-40,1320,1200,700,0,'#6f4663');rr(c,120,1420,840,260,18,'#85567a');ell(c,540,1550,26,26,'#f2c766')
    # foto de papá con maleta
    c.save();c.translate(350,930);c.rotate(-.05);rr(c,-220,-300,440,600,16,'#f0c04f');rr(c,-186,-266,372,532,8,'#a9dbe8');c.rectangle(-186,-266,372,532);c.clip();ell(c,0,310,300,130,'#8cc98a')
    c.save();c.translate(-20,-70);c.move_to(-60,95);c.curve_to(-110,130,-100,300,-100,360);c.line_to(100,360);c.curve_to(100,300,110,130,60,95);c.close_path();c.set_source_rgba(*hx('#e8e2d6'));c.fill();line(c,[(0,110),(0,360)],5,'#b9b09c')
    ell(c,0,-10,112,108,HR);ell(c,0,18,98,90,NS);c.move_to(-98,24);c.curve_to(-90,140,90,140,98,24);c.curve_to(60,60,-60,60,-98,24);c.close_path();c.set_source_rgba(*hx(HR));c.fill()
    for q in(-1,1):eye(c,q*36,12,0,0,1,22,q,'#4a2b1c');line(c,[(q*54,-26),(q*18,-28)],10,HR)
    line(c,[(-18,72),(0,84),(18,72)],7,'#ffffff');c.restore();rr(c,88,130,130,170,16,'#d9634f');rr(c,120,104,60,34,10,'#8a3a30');c.restore()
    # nota
    k=back((u-.35)/.3) if u>.35 else 0
    if k>0:
        c.save();c.translate(770,960);c.rotate(.07);c.scale(k,k);rr(c,-170,-190,340,380,6,'#fff3a8');rr(c,-46,-214,92,44,4,hx('#ffffff',.7))
        for i,(w,q) in enumerate((('VUELVO','#33406e'),('MAÑANA','#d23c33'),('Papá','#33406e'))):text(c,w,0,-74+i*98,86,q,'Gochi Hand')
        c.restore()
    return mp('p',(.56,.55,.78),[(560,900,560,(.42,.36,.2))]),None
def lowdoor(c,t,day=0,k=0):
    """base de la puerta a ras de suelo"""
    full(c,'#e8b98f' if day else'#8486c6');rr(c,60,-400,960,1500,0,'#f3ecff');rr(c,130,-400,820,1420,0,'#b5705d')
    for x in(200,570):rr(c,x,-300,310,1150,20,'#9c5b4b');rr(c,x+24,-270,262,1090,14,'#a96655')
    c.rectangle(0,1100,W,900);c.set_source_rgba(*hx('#b07a55' if day else'#6d5688'));c.fill()
    c.rectangle(0,1020,60,80);c.rectangle(1020,1020,60,80);c.set_source_rgba(*hx('#f3ecff'));c.fill()
    grad(c,0,1020,0,1100,[(0,'#fffbe0'),(1,'#ffe08a')]);c.rectangle(130,1020,820,80);c.fill()
    poly(c,[(130,1100),(950,1100),(1130,1700),(-50,1700)],hx('#ffe9a0',.55))
    for i in range(5):line(c,[(0,1190+i*130),(W,1190+i*130)],5,hx('#3a2c52',.35))
def s_under(c,u,d,t):
    q=T(6)-T(5);z=ss((u-q)/1.2);cam(c,1.0+.05*u+.22*z,540,1030);lowdoor(c,t)
    if u>q+.7:
        a=ss((u-q-.7)/.3)
        for x in(400,680):
            for i in range(12):
                if i%2==0:g=i*math.pi/6;c.new_path();c.set_line_width(7);c.set_source_rgba(*hx('#ff5a4d',a));c.save();c.translate(x,1158);c.scale(1,.5);c.arc(0,0,74,g,g+.4);c.restore();c.stroke()
    def post(c):cam(c,1.0+.05*u+.22*z,540,1030);glow(c,540,1080,680,300,'#ffe9a0',.4)
    return mp('u',(.5,.5,.76),[(540,1100,460,(.5,.44,.24))],vig=.75),post
def s_hall(c,u,d,t):
    q=T(8)-T(7);full(c,'#5b567f')
    for i in range(12):rr(c,i*96,0,44,1500,0,'#645f8a')
    for x,y,w,h in((60,480,190,240),(70,790,150,190)):rr(c,x,y,w,h,8,'#3f3a5c');rr(c,x+18,y+18,w-36,h-36,4,'#8a86ae')
    c.rectangle(0,1500,W,500);c.set_source_rgba(*hx('#4a3b57'));c.fill();poly(c,[(140,1500),(940,1500),(1200,1920),(-120,1920)],'#8d4a55')
    z=ss(u/d);cam(c,1.0+.14*z,600,800);door(c,800,1020,1.02,light=0)
    glow(c,540,220,700,420,'#ffe9a0',.5);line(c,[(540,-50),(540,60)],8,'#2b2540');ell(c,540,92,80,44,'#ffe9ae')
    shade(c,430+14*math.sin(t*.8)+30*ss((u-q)/1),470,1.0,t)
    return mp('h',(.62,.58,.74),[(560,300,560,(.34,.3,.18))],vig=.8),None
def s_doortalk(c,u,d,t):
    cam(c,1.25+.12*u/d,600,760,4*math.sin(t*50));return s_door(c,u,d,t)[0],None
def s_knob(c,u,d,t):
    a=.55*ss((u-.3)/.9)+.06*math.sin(t*23)*(u>.3);full(c,'#b5705d');rr(c,-200,-100,560,2200,30,'#9c5b4b');rr(c,-160,-60,480,2100,24,'#a96655')
    c.rectangle(930,0,200,H);c.set_source_rgba(*hx('#f3ecff'));c.fill();grad(c,905,0,945,0,[(0,hx('#ffe9a0',0)),(.5,'#fff6cf'),(1,hx('#ffe9a0',0))]);c.rectangle(905,0,40,H);c.fill()
    cam(c,1+.14*u/d,600,900);rr(c,620,620,190,560,95,'#b98a36');rr(c,640,640,150,520,75,'#d9a441');ell(c,715,1070,24,24,'#5a3d18');poly(c,[(705,1070),(725,1070),(735,1125),(695,1125)],'#5a3d18')
    c.save();c.translate(715,820);c.rotate(-a);line(c,[(4,14),(-390,14)],96,hx('#5a3d18',.5));line(c,[(0,0),(-390,0)],88,'#f2c766');line(c,[(-20,-18),(-370,-18)],16,hx('#ffffff',.55));ell(c,0,0,74,74,'#e6b54e');ell(c,-14,-16,24,20,hx('#ffffff',.45));c.restore()
    return mp('k',(.48,.46,.7),[(560,830,440,(.46,.4,.24))],vig=.75),None
def s_pull(c,u,d,t):
    nw(c,1.1,0,-20*u);e=ss((u-.5)/1.1);cam(c,1.05+.18*e,520,900+140*e,kick(max(0,u-.5),20) if u>.5 else 0)
    c.save();p=500*e
    c.rectangle(-300,-200,1800,1700);c.clip();grabbed(c,t,pull=p,shake=4,face=dict(lx=.2,ly=.6 if e<.5 else -.6,op=1.15,brow=-.9,mouth='o' if u<.5 else'scream',la=[(-64,138),(-130,60),(-120,-60*e+120)],ra=[(64,138),(130,60),(120,-60*e+120)]));c.restore()
    def post(c):full(c,hx('#0a0713',ss((u-d+.35)/.35)))
    return nm('g',500,800,640),post
def den(c,t,edge=1):
    """debajo de la cama, mirando hacia el cuarto"""
    full(c,'#2a2140');c.rectangle(0,1240,W,700);c.set_source_rgba(*hx('#43345c'));c.fill()
    for i in range(6):line(c,[(0,1290+i*110),(W,1290+i*110)],4,hx('#1b1430',.6))
    for i in range(9):rr(c,i*130-20,0,104,300,0,'#5b3f52');rr(c,i*130-20,290,104,16,6,'#7a566e')
    r=random.Random(7)
    for i in range(26):x=r.random()*W;y=(r.random()*1500+t*14*(1+i%3))%1500;ell(c,x+12*math.sin(t+i),y,4,4,hx('#ffe9c0',.35))
def s_eyes(c,u,d,t):
    den(c,t);cam(c,1+.14*u/d,560,820);o=back((u-1.0)/.25) if u>1.0 else 0
    if o>0:
        c.push_group();monster(c,690,640,1.5,body=1,op=blink(t,3.1)*min(1,o),lx=-.5,ly=.5,mouth='none');c.pop_group_to_source();c.paint_with_alpha(.30)
        for q in(-1,1):
            c.save();c.translate(690+q*111,598);k=min(1,o)*blink(t,3.1);c.scale(1,max(.05,k));ell(c,0,0,62,66,'#ffe08a');ell(c,-16,14,34,38,'#d98a1f');ell(c,-18,15,17,20,'#1d0f16');ell(c,-2,-8,12,12,'#ffffff');c.restore()
    nina(c,230,950,1.35,lx=.8,ly=-.6,op=1.12,brow=-.9,mouth='flat' if u<1 else'o',bob=math.sin(t*30)*1.5,la=[(-64,138),(-90,200),(-10,170)],ra=[(64,138),(90,200),(14,180)])
    def post(c):
        cam(c,1+.14*u/d,560,820)
        for q in(-1,1):glow(c,690+q*111,598,230,230,'#ffcf5c',.34*min(1,o))
    return mp('e',(.50,.48,.72),[(240,1080,380,(.35,.3,.22)),(690,600,300,(.55,.5,.3))],vig=.7),post
def s_brace(c,u,d,t):
    den(c,t);q=.85;z=ss((u-q)/.5);cam(c,1+.3*z+.03*u,540+60*z,860+130*z)
    furarm(c,[(1250,1250),(900,1050),(560,840)],330);fur(c,440,760,210,190,FU,30,.08,3)
    for a,l in((-1.25,1),(-.75,1.1),(-.25,1.05),(.75,.85)):
        x=440+math.sin(a)*260*l;y=760-math.cos(a)*230*l;line(c,[(440+math.sin(a)*120,760-math.cos(a)*110),(x,y)],110,FU);ell(c,x+math.sin(a)*30,y-math.cos(a)*30,36,36,FU3)
    ell(c,430,790,110,96,'#c98fa8');cols=['#ff6b5e','#ffd35c','#5fc9e8','#8ee07a','#ff9ed0']
    for i in range(11):
        g=-1+2*i/10;x=690+g*118-70*(1-g*g)*-.6;y=940-g*190;r=39;ell(c,x+5,y+8,r,r,hx('#2a1638',.5));ell(c,x,y,r,r,cols[i%5]);ell(c,x-12,y-13,11,9,hx('#ffffff',.75))
        if i in(3,4,5,6):text(c,'NINA'[6-i],x,y+15,44,'#33202a')
    def post(c):
        cam(c,1+.3*z+.03*u,540+60*z,860+130*z);glow(c,720,920,420,420,'#ffd98a',.28*z)
    return mp('b',(.56,.52,.76),[(640,860,460,(.42,.38,.22))],vig=.65),post
def s_past(c,u,d,t):
    nw(c,1.1,0,60,1);cam(c,1.02+.1*u/d,540,900);bed(c)
    furarm(c,[(1060,1400),(900,1230),(700,1130)],150);fur(c,660,1110,92,84,FU,18,.09,3)
    for i in range(3):line(c,[(640,1080+i*34),(566,1064+i*42)],42,FU);ell(c,556,1062+i*42,17,15,FU3)
    k=ss((u-.4)/.6);bracelet(c,770-60*(1-k),1150-30*(1-k),84,-1.0,.35)
    # Nina pequeña, sentada en el suelo
    c.save();c.translate(330,1000);c.scale(1.25,1.25);line(c,[(-40,290),(-120,330)],56,'#f0a63f');line(c,[(40,290),(130,330)],56,'#f0a63f')
    c.move_to(-54,98);c.curve_to(-80,140,-86,240,-92,310);c.line_to(92,310);c.curve_to(86,240,80,140,54,98);c.close_path();c.set_source_rgba(*hx('#ffc65c'));c.fill();star(c,0,200,34,'#ffffff')
    line(c,[(-64,138),(-100,200),(-60,250)],42,'#f0a63f');ell(c,-60,250,22,22,NS);line(c,[(64,138),(150,170),(255,120)],42,'#f0a63f');ell(c,262,118,24,24,NS)
    c.translate(0,math.sin(t*4)*3);c.scale(1.04,1.04);nhead(c,lx=.8,ly=.6,op=blink(t,2.3),mouth='grin');c.restore()
    return mp('pa',(.98,.9,.8),[(500,900,700,(.1,.1,.02))],vig=.35),None
def s_draw(c,u,d,t):
    full(c,'#8a5f7c')
    for i in range(8):line(c,[(0,120+i*250),(W,140+i*250)],6,hx('#6d4763',.8))
    k=back(u/.3);cam(c,(.86+.14*k)*(1+.07*u/d),540,860);c.save();c.translate(540,800);c.rotate(-.03);rr(c,-420,-500,860,1080,6,hx('#2b1826',.4));rr(c,-440,-520,880,1080,6,'#fffaf0')
    r=random.Random(int(t*6))
    def cr(p,w,col):
        for o in range(3):line(c,[(x+r.uniform(-4,4),y+r.uniform(-4,4)) for x,y in p],w,hx(col,.62))
    circ=lambda x,y,rx,ry,n=22:[(x+rx*math.cos(i*2*math.pi/n),y+ry*math.sin(i*2*math.pi/n)) for i in range(n+1)]
    text(c,'MI MONSTRUO',0,-372,128,'#d23c33','Gochi Hand')
    cr(circ(110,0,190,170),13,'#7a5590')
    for i in range(13):cr([(110-165+i*27,-86+abs(i-6)*13),(110-150+i*24,100-abs(i-6)*7)],15,'#a880c0')
    for q in(-1,1):
        cr(circ(110+q*170,40,40,120),12,'#7a5590');ell(c,110+q*66,-34,38,40,'#ffffff');cr(circ(110+q*66,-34,38,40),8,'#33202a');ell(c,110+q*66,-28,15,17,'#d98a1f')
        cr([(110+q*60,170),(110+q*66,350)],16,'#7a5590')
    cr([(50,66),(110,106),(170,66)],10,'#33202a');cr([(-60,90),(-140,170),(-218,190)],16,'#7a5590')
    cr(circ(-280,60,70,66),10,'#2b1c24');cr([(-346,40),(-368,90),(-360,140)],13,'#2b1c24');cr([(-214,40),(-192,90),(-200,140)],13,'#2b1c24')
    for q in(-1,1):ell(c,-280+q*24,50,7,9,'#33202a');cr([(-280+q*22,262),(-280+q*28,350)],10,'#33202a')
    cr([(-304,82),(-280,100),(-256,82)],7,'#d23c33');cr([(-280,128),(-340,262),(-220,262),(-280,128)],11,'#f0a63f');cr([(-300,160),(-218,190)],9,'#33202a')
    cr([(-400,362),(400,366)],14,'#6fb35f');cr(circ(-330,-250,46,46),12,'#f0c04f');poly(c,[(-20,-160),(-4,-190),(12,-160),(-4,-140)],'#ff6b5e');c.restore()
    for i,(x,col) in enumerate(((190,'#ff6b5e'),(330,'#5fc9e8'),(800,'#8ee07a'))):
        c.save();c.translate(x,1530+i*20);c.rotate(.5-i*.6);rr(c,-26,-110,52,220,8,col);poly(c,[(-22,-110),(22,-110),(0,-160)],col);rr(c,-26,-50,52,90,0,hx('#ffffff',.35));c.restore()
    return mp('dr',(.8,.74,.76),[(540,800,640,(.2,.2,.14))],vig=.5),None
def s_alone(c,u,d,t):
    nw(c,1.1,0,0,1);cam(c,1.04+.1*u/d,600,1050);bed(c)
    c.save();c.rectangle(-60,1006,1300,480);c.clip();c.push_group();monster(c,760,1172,.8,body=0,op=blink(t,2.2)*.85,lx=-.9,ly=.1,mouth='sad',brow=-.9);c.pop_group_to_source();c.paint_with_alpha(.92);c.restore()
    x=430-u*130
    for q in(-1,1):
        w=math.sin(u*8)*q*34;line(c,[(x+q*34,640),(x+q*40+w,1330)],84,'#4d6fae');rr(c,x+q*40+w-90,1330,150,74,30,'#ffffff');rr(c,x+q*40+w-90,1380,150,24,10,'#ff8f6b')
    rr(c,x-140,60,290,520,60,'#ff8f6b');rr(c,x-150,300,300,380,40,'#7fc7b4')
    return mp('al',(.80,.72,.74),[(730,1230,300,(.12,.12,.12))],vig=.6),None
def s_hug(c,u,d,t):
    den(c,t);cam(c,1+.12*u/d,540,860);monster(c,640,700,1.65,op=blink(t,3) if u<1.3 else .1 if u>1.45 else .5,lx=-.5,ly=.6,mouth='smile',brow=-.4,bob=math.sin(t*2)*3)
    nina(c,350,930,1.5,lx=.7,ly=-.7,op=blink(t,2.4),brow=-.4,mouth='smile',tear=u*.5+.05,bob=math.sin(t*2)*2,ra=[(64,138),(130,150),(180,110)])
    c.save();c.translate(640,700);c.scale(1.65,1.65);q=furarm(c,[(150,330),(80,420),(-120,300)],84);fur(c,-140,296,54,48,FU,14,.08,4);bracelet(c,q[-5][0],q[-5][1],50,1.35);c.restore()
    def post(c):glow(c,540,820,760,700,'#ffc978',.22)
    return mp('hu',(.66,.58,.70),[(500,860,560,(.36,.32,.2))],vig=.6),post
def s_fingers(c,u,d,t):
    den(c,t);e=ss(u/1.8);cam(c,1+.1*u/d,540,860)
    c.rectangle(0,300,W,940);c.set_source_rgba(*hx('#565096'));c.fill();glow(c,760,800,700,560,'#c9c4ff',.6);rr(c,-10,300,150,960,0,'#3a2a48');c.rectangle(0,300,W,60);c.set_source_rgba(*hx('#e3795f'));c.fill()
    longhand(c,930-420*e,1010+8*math.sin(t*5),1.25,t,-.05);longhand(c,1130-330*ss((u-.8)/1.6),700,1.0,t+2,-.22)
    nina(c,215,985,1.25,lx=.9,ly=-.3,op=1.15,brow=-.9,mouth='o',bob=math.sin(t*38)*2,la=[(-64,138),(-90,190),(-30,120)],ra=[(64,138),(90,190),(30,120)])
    return mp('fi',(.50,.48,.74),[(200,1090,340,(.42,.36,.26)),(600,900,420,(.2,.2,.24))],vig=.75),None
def s_roar(c,u,d,t):
    den(c,t);q=1.95;r=u>q;a=math.exp(-max(0,u-q)*1.1)*(r);cam(c,1.02+.28*back((u-q)/.2)*(r)+.03*u,540,800,18*a*math.sin(u*71),14*a*math.sin(u*59))
    if r:
        for i in range(18):g=i*math.pi/9+.1;l=ss((u-q)/.3);line(c,[(540+math.cos(g)*430,700+math.sin(g)*430),(540+math.cos(g)*(430+500*l),700+math.sin(g)*(430+500*l))],16,hx('#ffd98a',.5*a))
    monster(c,560,680,1.75,op=1.1,lx=.5 if not r else 0,ly=0,mouth='roar' if r else'none',brow=.9,seed=3+int(t*12)%3)
    nina(c,300,1215,1.2,lx=.5,ly=-.6,op=.1 if r else 1,brow=-.8,mouth='flat',la=[(-64,138),(-110,120),(-104,40)],ra=[(64,138),(110,120),(104,40)])
    c.save();c.translate(560,680);c.scale(1.75,1.75);z=furarm(c,[(170,330),(80,520),(-110,500)],96);fur(c,-140,484,60,52,FU,14,.08,4);bracelet(c,z[-5][0],z[-5][1],56,1.3);c.restore()
    return mp('ro',(.56,.48,.70),[(560,720,520,(.44,.38,.22))],vig=.65),None
def s_quiet(c,u,d,t):
    P(c,bg('wd',lambda:wall(0,9,0)),1.0);cam(c,1.12-.08*u/d,540,900);door(c,560,790,1.06,light=0,op=.45)
    r=random.Random(3)
    for i in range(16):
        g=(u*.35+r.random())%1;x=560+(r.random()-.5)*500;ell(c,x+20*math.sin(t+i),1250-g*700,10*(1-g)+3,10*(1-g)+3,hx('#0b0913',.75*(1-g)))
    ell(c,330,1500,110,20,hx('#2b1c40',.5));ell(c,330,1440,66,60,'#e6d2b0');ell(c,330,1370,54,50,'#e6d2b0')
    for q in(-1,1):ell(c,330+q*38,1326,18,18,'#e6d2b0');ell(c,330+q*18,1366,6,7,'#33202a');ell(c,330+q*62,1440,24,20,'#e6d2b0')
    def post(c):glow(c,560,800,420,620,'#ffe9a0',.2)
    return mp('q',(.44,.47,.78),[(560,800,460,(.34,.3,.2))],vig=.7),post
def s_morn(c,u,d,t):
    nw(c,1.05,0,0,1);cam(c,1.04+.08*u/d,540,860);k=ss((u-.9)/.2)
    rr(c,-90,470,420,560,40,'#a9647b');rr(c,60,800,620,260,90,'#ffffff');nina(c,400,800,1.7,op=(.1 if u<.9 else blink(t,3)),lx=.8*k,ly=-.1,mouth='flat' if u<1 else'smile',brow=0,la=[(-64,138),(-100,170),(-70,60 if u<.9 else 200)],bob=0)
    rr(c,-60,1110,1300,900,60,'#e3795f')
    for i in range(12):
        for j in range(6):star(c,-10+i*104+(j%2)*52,1210+j*120,22,hx('#ffd9a0',.7))
    rr(c,-60,1100,1300,70,34,'#f7a58e')
    if u>.6:
        for i in range(3):
            a=.5+.5*math.sin(t*16-i)
            for q in(-.4,0,.4):pass
            c.new_path();c.set_line_width(12);c.set_source_rgba(*hx('#ffffff',.85*a));c.arc(980,820,60+i*46,math.pi*.78,math.pi*1.22);c.stroke()
    return mp('m',(.96,.9,.82),[(540,800,700,(.1,.1,.08))],vig=.35),None
def s_door2(c,u,d,t):
    cam(c,1.02+.24*ss((u-.3)/1.6),540,1040);lowdoor(c,t,1)
    return mp('m2',(.90,.82,.76),[(540,1080,560,(.12,.14,.1))],vig=.5),None
def s_run(c,u,d,t):
    P(c,bg('wd1',lambda:wall(1,9,0)),1.0);cam(c,1.04+.12*u/d,560,900);door(c,800,800,.98,day=1);w=math.sin(u*15)
    nina(c,310+130*ss(u/d),850+abs(w)*-22,1.35,legs=1+w*1.6,lx=.8,ly=-.1,op=blink(t,3),brow=.0,mouth='grin',la=[(-64,138),(-130,170),(-140+w*20,110)],ra=[(64,138),(140,140),(205,90)])
    return mp('m',(.96,.9,.82),[(540,800,700,(.1,.1,.08))],vig=.35),None
def s_again(c,u,d,t):
    nw(c,1.1,0,0,1);q=.55;e=ss((u-q)/.22);z=ss((u-1.5)/.4);cam(c,1.0+.03*u+.15*z,540-20*z,960+20*z,kick(max(0,u-q-.15),20) if u>q+.15 else 0)
    grabbed(c,t,shake=3*e,reach=e,bz=1,face=dict(lx=.8 if u<q+.3 else .35,ly=0 if u<q+.3 else .95,op=1.1,brow=0 if u<q+.2 else -.9,mouth='smile' if u<q+.2 else'o'))
    return mp('ag',(.80,.70,.72),[(480,800,620,(.2,.18,.12))],vig=.6),None
def s_end(c,u,d,t):
    full(c,'#12101c');a=ss(u/.35)
    c.save();c.rectangle(0,0,W/2-6,H);c.clip();full(c,'#e8b98f');door(c,270,1130+50*(1-a),.86);c.restore()
    c.save();c.rectangle(W/2+6,0,W,H);c.clip();full(c,'#3d2f5c');monster(c,812,1040+50*(1-a),.98,op=blink(t,3),lx=-.7,ly=.1,brow=-.9,mouth='sad');c.restore()
    def post(c):
        grad(c,0,150,0,760,[(0,hx('#0d0a14',.96)),(.75,hx('#0d0a14',.8)),(1,hx('#0d0a14',0))]);c.rectangle(0,0,W,760);c.fill()
        c.save();c.translate(540,430);k=back(u/.4);c.scale(k,k);text(c,'¿ABRO',0,-20,120,'#ffffff',stroke=18);text(c,'LA PUERTA?',0,100,120,'#ff5a4d',stroke=18);c.restore()
        k=back((u-.5)/.35) if u>.5 else 0
        if k>0:
            for x,n,col in((270,'SÍ','#4f9a68'),(810,'NO','#d85a55')):c.save();c.translate(x,1590);c.scale(k,k);rr(c,-122,-74,244,148,74,'#12101c');rr(c,-110,-62,220,124,62,col);text(c,n,0,30,84,'#ffffff');c.restore()
    return mp('end',(.88,.88,.95),vig=.5),post
A=[(0,s_grab),(1,s_scream),(2,s_door),(3,s_tight),(4,s_photo),(5,s_under),(7,s_doortalk),(8,s_hall),(9,s_knob),(10,s_pull),(11,s_eyes),(12,s_brace),(13,s_past),(14,s_draw),(15,s_alone),(16,s_hug),(17,s_fingers),(18,s_roar),(19,s_quiet),(20,s_morn),(21,s_door2),(22,s_run),(23,s_again),(24,s_end)]
ST=[0]+[T(i)-.10 for i,_ in A[1:]]+[TJ['total']]
DLG=(2,7,21)
def chunks():
    out=[]
    for l in LN[:-1]:
        q=l['i'] in DLG;w=l['x'].upper().split();g=[];cur=[]
        for x in w:
            if cur and(len(' '.join(cur+[x]))>14 or cur[-1][-1] in',.?:'):g.append(cur);cur=[]
            cur.append(x)
        g.append(cur);n=[len(' '.join(k))+1.5 for k in g];t=l['t']
        for j,k in enumerate(g):
            e=t+l['d']*n[j]/sum(n);s=' '.join(k)
            if q:s=('«' if j==0 else'')+s+('»' if j==len(g)-1 else'')
            out.append([t-.04,e-.04,s,q or j==len(g)-1]);t=e
    for a,b in zip(out,out[1:]):a[1]=min(b[0],a[1]+.45) if b[0]-a[1]>.05 else b[0]
    return out
CH=chunks()
def hour(t):return('NOCHE','3:07') if t<T(5)-.1 else('NOCHE','3:08') if t<T(9)-.1 else('NOCHE','3:09') if t<T(13)-.1 else('HACE','5 AÑOS') if t<T(15)-.1 else('HACE','1 AÑO') if t<T(16)-.1 else('NOCHE','3:09') if t<T(17)-.1 else('NOCHE','3:10') if t<T(20)-.1 else('MAÑANA','7:30')
def frame(t):
    i=max(k for k in range(len(A)) if ST[k]<=t+1e-6);u=t-ST[i];d=ST[i+1]-ST[i]
    s,c=new();c.save();m,post=A[i][1](c,u,d,t);c.restore()
    a=arr(s);f=cv2.multiply(a[:,:,:3],m,scale=1/255);a[:,:,:3]=f;a[:,:,3]=255;s.mark_dirty()
    if post:c.save();post(c);c.restore()
    if i<len(A)-1:
        n,h=hour(t);c.select_font_face('CapSans');c.set_font_size(46);w2=c.text_extents(h)[4];c.set_font_size(34);w1=c.text_extents(n)[4];w=w1+w2+16+76
        rr(c,540-w/2,192,w,94,47,hx('#1b1722',.78));rr(c,540-w/2,192,w,94,47);c.set_line_width(4);c.set_source_rgba(*hx('#ff5a4d'));c.stroke()
        text(c,n,540-w/2+38,252,34,'#ffffff',al=0);text(c,h,540-w/2+54+w1,256,46,'#ff5a4d',al=0)
        for q in CH:
            if q[0]<=t<q[1]:
                k=.86+.14*back((t-q[0])/.14);c.save();c.translate(540,1330);c.select_font_face('CapSans');c.set_font_size(88);w=c.text_extents(q[2])[4];k*=min(1,960/w);c.scale(k,k)
                text(c,q[2],0,0,88,'#ff5a4d' if q[3] else'#ffffff',stroke=22);c.restore()
    if u<.07 and A[i][1] is s_pull:c.set_source_rgba(1,.3,.2,.35);c.paint()
    return arr(s)[:,:,:3].copy()
