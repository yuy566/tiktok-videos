import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
from draw import *
import json
TJ=json.load(open('vo/t.json'));LN=TJ['lines'];T=lambda i:LN[i]['t'];E=lambda i:LN[i]['t']+LN[i]['d']
def P(c,s,z=1,dx=0,dy=0):
    c.save();c.translate(W/2+dx,H/2+dy);c.scale(z,z);c.translate(-W/2,-H/2);c.set_source_surface(s,0,0);c.get_source().set_filter(C.FILTER_BILINEAR);c.get_source().set_extend(C.EXTEND_PAD);c.paint();c.restore()
def cam(c,z,cx=W/2,cy=H/2,dx=0,dy=0):c.translate(W/2+dx,H/2+dy);c.scale(z,z);c.translate(-cx,-cy)
def lmap(base,lights=(),vig=.45):
    """base rgb multiply + lights (x,y,r,rgb)"""
    y,x=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4
    m=np.ones((H//4,W//4,3),np.float32)*np.array(base,np.float32)
    for lx,ly,r,col in lights:m+=np.exp(-((x-lx)**2+(y-ly)**2)/(r*r))[...,None]*np.array(col,np.float32)
    d=((x-W/2)/(W*.75))**2+((y-H/2)/(H*.62))**2;m*=(1-vig*np.clip(d,0,1.4)/1.4)[...,None]
    return cv2.resize((np.clip(m,0,1)*255).astype(np.uint8)[...,::-1].copy(),(W,H))
BG={}
def bg(n,f):
    if n not in BG:BG[n]=f()
    return BG[n]
NIGHT=(.42,.46,.74)
MAPS={}
def mp(n,*a,**k):
    if n not in MAPS:MAPS[n]=lmap(*a,**k)
    return MAPS[n]
def blink(t,p=2.7):x=(t+.9)%p;return 1 if x>.16 else abs(x-.08)/.08

def tint(c,a):c.set_source_rgba(1,1,1,a)
# ---------- personajes ----------
def luna_head(c,lx=0,ly=0,op=1,brow=0,mouth='flat',tear=0,sh=0):
    h='#a8502f';d='#8a3f25'
    for q in(-1,1):
        ell(c,q*138,62,36,66,h,-q*.35);ell(c,q*118,8,17,17,'#f2c14e')
    ell(c,0,-8,126,122,h);ell(c,0,22,106,93,SK)
    ell(c,-66,50,20,13,hx('#ee8f80',.6));ell(c,66,50,20,13,hx('#ee8f80',.6))
    for x,y in((-58,40),(-72,44),(-64,34),(58,40),(72,44),(64,34)):ell(c,x,y,2.6,2.6,hx('#b8694a',.7))
    c.move_to(-114,28);c.curve_to(-122,-150,122,-150,114,28);c.curve_to(96,-14,70,-34,34,-42);c.curve_to(10,-46,-4,-52,-10,-66);c.curve_to(-22,-40,-84,-26,-114,28);c.close_path();c.set_source_rgba(*hx(h));c.fill()
    line(c,[(-70,-84),(-32,-108),(14,-112)],9,hx('#ffffff',.22));line(c,[(-10,-66),(-4,-92),(0,-128)],4,hx(d,.8))
    eye(c,-42,26,lx,ly,op,27,-1);eye(c,42,26,lx,ly,op,27,1);b=brow*11
    line(c,[(-64,-16-b),(-26,-16+b)],8,d);line(c,[(64,-16-b),(26,-16+b)],8,d);ell(c,0,48,7,5,'#d99b80')
    if tear:
        for q in(-1,1):ell(c,q*50,62+tear*40,7,11,hx('#a9d4ff',.9))
    mou(c,mouth)
def mou(c,m,x=0,y=0):
    c.save();c.translate(x,y)
    if m=='flat':line(c,[(-13,74),(13,74)],6,'#8c3b3b')
    elif m=='o':ell(c,0,76,11,14,'#7a2730')
    elif m=='smile':line(c,[(-24,68),(0,90),(24,68)],7,'#8c3b3b')
    elif m=='sad':line(c,[(-15,80),(0,67),(15,80)],6,'#8c3b3b')
    c.restore()
def luna(c,x,y,s,la=None,ra=None,bob=0,legs=1,**k):
    c.save();c.translate(x,y);c.scale(s,s)
    if legs:
        for q in(-1,1):line(c,[(q*30,290),(q*30,372)],30,'#fff3ea');rr(c,q*30-28,366,56,34,15,'#c8363c')
    c.move_to(-56,100);c.curve_to(-72,130,-80,210,-122,306);c.curve_to(-60,326,60,326,122,306);c.curve_to(80,210,72,130,56,100);c.close_path();c.set_source_rgba(*hx('#f2c14e'));c.fill()
    for i in range(-3,4):line(c,[(i*18,230),(i*31,304)],4,hx('#d9a132',.8))
    ell(c,0,180,24,24,'#fff6dd');ell(c,10,174,21,21,'#f2c14e')
    limb(c,la or[(-62,136),(-104,206),(-96,272)],42,'#e3ae3d');limb(c,ra or[(62,136),(104,206),(96,272)],42,'#e3ae3d')
    c.translate(0,bob);luna_head(c,**k);c.restore()
def leo_head(c,lx=0,ly=0,op=1,brow=0,mouth='flat'):
    h='#3b2a22'
    for a in range(9):ell(c,-112+a*28,-52-46*math.sin(a/8*math.pi),36,36,h)
    ell(c,0,-20,120,104,h);ell(c,-108,36,18,24,SK);ell(c,108,36,18,24,SK);ell(c,0,24,106,92,SK)
    for a in range(6):ell(c,-80+a*32,-50-8*math.sin(a/5*math.pi),25,24,h)
    ell(c,-66,52,20,13,hx('#ee8f80',.6));ell(c,66,52,20,13,hx('#ee8f80',.6))
    eye(c,-40,28,lx,ly,op,26,-1);eye(c,40,28,lx,ly,op,26,1);b=brow*11
    line(c,[(-60,-12-b),(-24,-12+b)],9,h);line(c,[(60,-12-b),(24,-12+b)],9,h);ell(c,0,50,7,5,'#d99b80');mou(c,mouth)
def leo(c,x,y,s,la=None,ra=None,bob=0,**k):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-60,100);c.curve_to(-84,120,-88,250,-90,330);c.line_to(90,330);c.curve_to(88,250,84,120,60,100);c.close_path();c.save();c.set_source_rgba(*hx('#5aa36b'));c.fill_preserve();c.clip()
    for j in range(5):c.rectangle(-120,130+j*44,240,20);c.set_source_rgba(*hx('#eaf4e2'));c.fill()
    c.restore();limb(c,la or[(-68,140),(-112,210),(-70,268)],42,'#4b8f5c');limb(c,ra or[(68,140),(112,210),(70,268)],42,'#4b8f5c')
    c.translate(0,bob);leo_head(c,**k);c.restore()
def ma(c,x,y,s,la=None,ra=None,bob=0,op=1,lx=0,ly=0,mouth='flat',brow=0,tear=0):
    h='#4a2d3f';A='#3f8f93';B='#347a7e'
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-60,100);c.curve_to(-92,130,-84,300,-110,560);c.line_to(110,560);c.curve_to(84,300,92,130,60,100);c.close_path();c.set_source_rgba(*hx(A));c.fill()
    c.move_to(-34,96);c.line_to(0,140);c.line_to(34,96);c.close_path();c.set_source_rgba(*hx(SK));c.fill()
    c.move_to(-58,190);c.line_to(58,190);c.line_to(84,560);c.line_to(-84,560);c.close_path();c.set_source_rgba(*hx('#f7eee2'));c.fill()
    line(c,[(-54,192),(-42,112)],10,'#f7eee2');line(c,[(54,192),(42,112)],10,'#f7eee2');rr(c,-34,300,68,56,10,'#e4d3bd')
    limb(c,la or[(-72,140),(-122,220),(-96,300)],44,B);limb(c,ra or[(72,140),(122,220),(96,300)],44,B)
    c.translate(0,bob);ell(c,0,-126,54,46,h);ell(c,0,-4,124,116,h);ell(c,0,24,106,94,SK)
    c.move_to(-114,40);c.curve_to(-122,-140,122,-140,114,40);c.curve_to(98,-20,50,-52,-20,-60);c.curve_to(-50,-40,-96,-20,-114,40);c.close_path();c.set_source_rgba(*hx(h));c.fill()
    line(c,[(-64,-80),(-28,-102),(16,-106)],9,hx('#ffffff',.16));ell(c,-108,72,8,8,'#f2c14e');ell(c,108,72,8,8,'#f2c14e')
    eye(c,-42,28,lx,ly,op,27,-1);eye(c,42,28,lx,ly,op,27,1);b=brow*10
    line(c,[(-64,-14-b),(-26,-14+b)],7,h);line(c,[(64,-14-b),(26,-14+b)],7,h)
    ell(c,-66,56,20,13,hx('#ee8f80',.55));ell(c,66,56,20,13,hx('#ee8f80',.55));ell(c,0,50,7,5,'#d99b80')
    if tear>0:
        for q,o in((-1,0),(1,.35)):
            f=(tear+o)%1;ell(c,q*52,58+f*62,7,11,hx('#b9dcff',.95*(1-f*.6)))
    mou(c,mouth);c.restore()
# ---------- decorados ----------
def room(bl=12):
    s,c=new();c.set_source_rgba(*hx('#d98f6f'));c.paint()
    for i in range(12):rr(c,i*96,0,40,1250,0,hx('#e2a283',.75))
    for i in range(12):
        for j in range(8):x=i*96+68;y=90+j*160+(i%2)*80;poly(c,[(x,y-16),(x+10,y),(x,y+16),(x-10,y)],hx('#f3cda6',.7))
    rr(c,60,230,320,430,10,'#f7ead6');rr(c,82,252,276,386,4,'#1f2a50')
    for i in range(26):x=90+(i*53)%262;y=260+(i*97)%340;line(c,[(x,y),(x-8,y+34)],3,hx('#a9c4f0',.6))
    line(c,[(220,252),(220,638)],12,'#f7ead6');line(c,[(82,445),(358,445)],12,'#f7ead6')
    for q,x in((1,40),(-1,400)):poly(c,[(x,200),(x+q*90,200),(x+q*30,700),(x,700)],'#8d3b4a')
    line(c,[(10,200),(430,200)],16,'#6b3d28')
    rr(c,720,330,300,26,6,'#7a4a30')
    for x,w,h,k in((740,60,120,'#c2574a'),(806,40,150,'#e8b04a'),(850,46,110,'#4f7fae'),(930,70,90,'#6aa06a')):rr(c,x,330-h,w,h,8,k)
    rr(c,740,470,120,150,6,'#7a4a30');rr(c,752,482,96,126,3,'#e9d9bd');rr(c,890,500,110,110,6,'#7a4a30');rr(c,902,512,86,86,3,'#b8d3d0')
    c.rectangle(0,1050,W,240);c.set_source_rgba(*hx('#8a4f3a'));c.fill()
    for i in range(9):rr(c,i*130+16,1080,98,180,8,'#9c5d45')
    c.rectangle(0,1036,W,22);c.set_source_rgba(*hx('#b0745a'));c.fill();c.rectangle(0,1290,W,630);c.set_source_rgba(*hx('#6b3f2c'));c.fill()
    for i in range(6):line(c,[(0,1330+i*105),(W,1330+i*105)],4,hx('#53301f',.7))
    return blur(s,bl) if bl else s
def lamp(c,t,x=540):
    a=.012*math.sin(t*1.3);c.save();c.translate(x,-60);c.rotate(a);line(c,[(0,0),(0,300)],8,'#3b2620');c.move_to(-150,420);c.curve_to(-130,300,-60,280,0,280);c.curve_to(60,280,130,300,150,420);c.close_path();c.set_source_rgba(*hx('#c8463c'));c.fill();ell(c,0,420,150,22,'#ffe9ae');c.restore()
def chair(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):rr(c,q*140-20,-420,40,760,16,'#7a4427')
    rr(c,-150,-410,300,70,26,'#8f5332')
    for i in(-1,0,1):rr(c,i*78-16,-350,32,330,10,'#8f5332')
    rr(c,-150,-60,300,44,14,'#8f5332');c.restore()
def table(c,y,cloth='#f3e8d6'):
    ell(c,540,y+60,820,130,cloth);c.rectangle(-300,y+60,1700,1200);c.set_source_rgba(*hx('#e0d0b8'));c.fill();ell(c,540,y+54,820,122,cloth)
    for i in range(-6,20):line(c,[(i*110-40,y+176-abs(i*110-580)**2/6800),(i*110-60,y+1300)],10,hx('#cdb89a',.55))
def plate(c,x,y,s=1,soup=1,t=0,steam=1):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,4,16,196,50,hx('#6b4a35',.35));ell(c,0,0,190,48,'#ffffff');ell(c,0,-2,150,35,'#dfe6ee');ell(c,0,2,140,31,'#f7f4ef')
    if soup>0:
        ell(c,0,2,136*soup**.5,29*soup**.5,'#e07b35');ell(c,-10,-3,100*soup**.5,15*soup**.5,hx('#f0a052',.7))
        if soup>.8:
            for a,b in((-50,2),(20,10),(62,-4),(-12,-8)):ell(c,a,b,11,6,'#5d9a4c')
    if steam:
        for i in range(3):
            p=[(-50+i*50+16*math.sin(t*1.7+i*2+q*.8),-40-q*34) for q in range(6)]
            for q in range(5):line(c,p[q:q+2],20-q*2,hx('#ffffff',.17*(1-q/5)))
    c.restore()
def spoon(c,x,y):line(c,[(x,y),(x+10,y+90)],12,'#c3c9d4');ell(c,x-2,y-16,17,26,'#d9dee8')
def candle(c,x,y,s,t,lit=1):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,4,58,15,'#b98a3a');rr(c,-20,-150,40,155,8,'#fff4e2');line(c,[(0,-150),(0,-168)],5,'#332222')
    if lit>0:
        f=1+.1*math.sin(t*13)+.07*math.sin(t*23);ell(c,2*math.sin(t*9),-196,15*lit,34*f*lit,'#ffa62e');ell(c,1,-187,8*lit,19*f*lit,'#fff3b0')
    c.restore()
def photo(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-190,-240,380,480,14,'#7a4a30');rr(c,-160,-210,320,420,6,'#bfe0ea');c.save();c.rectangle(-160,-210,320,420);c.clip();ell(c,0,260,260,120,'#8cc07a');luna(c,0,-20,1.0,mouth='smile',legs=0);c.restore()
    poly(c,[(60,-240),(130,-240),(190,-180),(190,-110)],'#17131c');c.restore()
def shoe_top(c,x,y,s,q,fl=0):
    c.save();c.translate(x,y);c.scale(s*q,s);ell(c,0,0,54,98,'#c8363c');ell(c,2,34,36,50,'#fff3ea');line(c,[(-40,0),(42,0)],14,'#9c252c');ell(c,-16,-62,14,9,hx('#ffffff',.5))
    if fl:ell(c,0,-50,48,46,hx('#ffffff',.55*fl))
    c.restore()
def print_(c,x,y,s,rot,q,a=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*q,s);ell(c,0,-34,40,58,hx('#7d5139',a));ell(c,-3,66,29,33,hx('#7d5139',a));ell(c,-4,-38,32,49,hx('#94644a',a));c.restore()
WARM=(.70,.62,.66)
def wm(n='w',**k):return mp(n,WARM,[(540,620,620,(.42,.36,.20))],**k)
# ---------- escenas ----------
def s_serve(c,u,d,t):
    P(c,bg('r',room),1.12+.04*u/d);cam(c,1+.13*u/d,540,1050);lamp(c,t);chair(c,540,1080,1.15);table(c,1130)
    f=ss((u-.1)/1.5);plate(c,540,1210,1.5,.15+.85*f,t);spoon(c,870,1190)
    X=600+40*math.sin(u*1.3)*.3+ss((u-1.7)/.6)*420;Y=960-ss((u-1.7)/.6)*160;tip=.55*(1-ss((u-1.5)/.4))
    if u<1.75:line(c,[(X-62,Y+36),(X-64,1190)],22*(1-.5*ss((u-1.2)/.5)),'#e07b35')
    line(c,[(1300,Y-420),(1050,Y-240),(X+250,Y-190)],120,'#347a7e');
    line(c,[(X+20,Y),(X+230,Y-250)],20,'#b9c0cc');ell(c,X+232,Y-196,54,50,SK)
    for i in range(4):line(c,[(X+190+i*20,Y-232+i*18),(X+230+i*18,Y-206+i*16)],26,SK)
    c.save();c.translate(X,Y);c.rotate(-tip);c.arc(0,0,74,0,math.pi);c.close_path();c.set_source_rgba(*hx('#a3abb9'));c.fill();ell(c,0,0,74,18,'#e07b35');c.restore()
    return wm(),None
def seated(c,t,u,girl=0,**kw):
    lamp(c,t);chair(c,540,1010,.95)
    if girl>0:
        c.push_group();luna(c,540,850,1.15,legs=0,mouth=kw.get('gm','smile'),op=blink(t),lx=kw.get('gx',0),bob=math.sin(t*2)*2);c.pop_group_to_source();c.paint_with_alpha(girl)
    ma(c,190,830,1.15,op=kw.get('mo',blink(t,3.3)),lx=.3,ly=.8,mouth=kw.get('mm','flat'),brow=-.4,bob=math.sin(t*1.7)*2)
    leo(c,890,920,1.1,op=blink(t,2.9),lx=kw.get('lx',-.2),ly=kw.get('ly',.8),mouth='flat',bob=math.sin(t*2.3)*2)
    table(c,1160);plate(c,190,1240,.8,1,t);plate(c,540,1210,.8,1,t);plate(c,890,1240,.8,1,t)
def s_wide(c,u,d,t):
    P(c,bg('r',room),1.05+.05*u/d);cam(c,1+.35*ss((u-.6)/(d-.6)),540,960);seated(c,t,u);return wm(),None
def s_sad(c,u,d,t):
    P(c,bg('r',room),1.2+.03*u,-60);cam(c,1+.12*u/d,540,850);luna(c,540,860,2.75,op=blink(t,2.4),lx=-.2 if u<1 else .3,ly=.55,brow=-.9,mouth='sad',bob=math.sin(t*2)*2,la=[(-62,136),(-90,200),(-30,236)],ra=[(62,136),(90,200),(30,236)])
    return wm('w2',vig=.6),None
def s_ask(c,u,d,t):
    P(c,bg('r',room),1.15+.02*u,-40);q=T(4)-T(3);cam(c,1+.16*u/d,600,820);talk=u<1.6 and int(u*7)%2==0
    ma(c,680,700,2.0,op=blink(t,3),lx=.75,ly=.45,mouth='flat',brow=-.5,bob=math.sin(t*1.8)*2)
    luna(c,270,1030,1.6,op=blink(t,2.5),lx=.7,ly=-.7,mouth='o' if talk else('sad' if u>q else'flat'),brow=-.6,ra=[(62,136),(120,130),(170,80)],bob=math.sin(t*2.6)*2)
    return wm(),None
def s_leo(c,u,d,t):
    P(c,bg('r',room),1.18+.02*u,60);cam(c,1+.13*u/d,540,900);leo(c,640,760,2.1,op=blink(t,3.2),lx=.1,ly=.85,brow=-.3,mouth='flat',bob=math.sin(t*3)*3)
    w=math.sin(u*9)*.35*(u<2.6);table(c,1240);plate(c,640,1330,1.1,1,t)
    luna(c,200,1080,1.45,legs=0,op=blink(t,2.5),lx=.8,ly=-.4,mouth='flat' if u<T(6)-T(5) else'sad',brow=-.7,ra=[(62,136),(140,90),(170+w*60,-10)],bob=math.sin(t*2.6)*2)
    small_hand(c,200+(170+w*60)*1.45,1080-10*1.45-20,1.5,w)
    return wm(),None
def floor_top():
    s,c=new(W,H*2);c.set_source_rgba(*hx('#7b4a33'));c.paint()
    for i in range(8):
        rr(c,i*150-40,0,144,H*2,0,'#8a553b' if i%2 else'#82503a')
        for j in range(8):line(c,[(i*150-40,(j*520+i*170)%3840),(i*150+104,(j*520+i*170)%3840)],5,hx('#5e3625',.8))
        for j in range(20):line(c,[(i*150+10+(j*37)%80,j*200),(i*150+14+(j*37)%80,j*200+110)],3,hx('#6b402c',.5))
    r=random.Random(4);b=s;s,c=new(W,H*2)
    for i in range(700):ell(c,540+r.gauss(0,200),r.random()*4000-80,r.uniform(50,120),r.uniform(40,100),hx('#fbf7ef',.3))
    blur(s,26);q=C.Context(b);q.set_source_surface(s,0,0);q.paint_with_alpha(.93);s=b;c=C.Context(s)
    for i in range(700):ell(c,540+r.gauss(0,290),r.random()*3840,r.uniform(2,7),r.uniform(2,7),hx('#ffffff',.8))
    return s
def s_flour(c,u,d,t):
    P(c,bg('r',room),1.12,-40,-140);cam(c,1+.08*u/d,540,1000);f=ss(u/(d*.9));r=random.Random(2)
    for i in range(60):
        g=i/60
        if g<f:ell(c,640+(r.random()-.5)*(300+640*f),1660+(r.random()-.5)*110,60+r.random()*70,14+r.random()*12,hx('#fffaf0',.75))
    luna(c,330,960,1.6,op=blink(t,2.6),lx=.7,ly=.6,brow=.7,mouth='flat',ra=[(62,136),(130,130),(175,90)],bob=math.sin(t*5)*2)
    c.save();c.translate(660,1050);c.rotate(1.9+.12*math.sin(u*8));rr(c,-85,-120,170,240,18,'#efe2c9');rr(c,-85,-50,170,90,0,'#d5574c');text(c,'HARINA',0,8,40,'#ffffff');c.restore()
    for i in range(70):
        g=(u*1.6+i/70)%1;ell(c,785+math.sin(i*7.3)*(14+50*g),1090+g*570,5+(i%5)*2,6+(i%4)*2,hx('#ffffff',.85))
    ell(c,610,1104,36,36,SK);return wm(),None
def steps(n):return [(540+(-1)**i*92,3300-i*230,(-1)**i) for i in range(n)]
FL=(.62,.60,.74)
def prints(c,k,sy):
    c.save();c.translate(0,-sy);c.set_source_surface(bg('f',floor_top),0,0);c.paint()
    for i,(x,y,q) in enumerate(steps(11)):
        a=ss((k-i)/.35)
        if a>0:print_(c,x,y,1.25*(1.25-.25*a),q*.06,-q,.9*a)
    c.restore()
def s_prints(c,u,d,t):
    cam(c,1.02+.03*u/d);prints(c,u/.52,1660-ss(u/d)*330)
    return mp('fl',FL,[(540,900,650,(.38,.34,.22))],vig=.7),None
def s_follow(c,u,d,t):
    q=T(11)-T(10);e=ss(u/(q+.5));cam(c,1.05+.12*ss((u-q)/1));sy=1330-1180*e;prints(c,99,sy)
    yy=steps(11)[10][1]-230-sy
    for g in(-1,1):shoe_top(c,540+g*92,yy+230*(g<0)*0+40,1.25,g,.6)
    c.save();c.translate(540,yy-70);c.scale(1,.42);ell(c,0,0,270,250,'#f2c14e');ell(c,0,0,200,190,'#e3ae3d');c.restore();ell(c,540,yy-90,120,112,'#a8502f')
    for g in(-1,1):ell(c,540+g*140,yy-80,34,56,'#a8502f');ell(c,540+g*112,yy-92,15,15,'#f2c14e')
    return mp('fl',FL,[(540,900,650,(.38,.34,.22))],vig=.7),None
def s_shoes(c,u,d,t):
    P(c,bg('r',room),1.6,0,-560);cam(c,1+.22*u/d,540,1200);q=T(13)-T(12);r=random.Random(5)
    for i in range(90):ell(c,540+(r.random()-.5)*1000,1480+(r.random()-.5)*150,40+r.random()*80,10+r.random()*14,hx('#fffaf0',.6))
    poly(c,[(180,300),(900,300),(960,760),(120,760)],'#f2c14e')
    for i in range(9):line(c,[(230+i*78,300),(180+i*90,756)],10,hx('#d9a132',.8))
    for g in(-1,1):
        x=540+g*150;line(c,[(x,760),(x,1350)],120,'#fff3ea');rr(c,x-130,1330,260,150,70,'#c8363c');rr(c,x-70,1340,140,44,20,'#fff3ea');line(c,[(x-74,1384),(x+74,1384)],24,'#9c252c');ell(c,x+44,1384,13,13,'#f2c14e')
        c.save();rr(c,x-130,1330,260,150,70);c.clip();f=.35+.65*ss(u/q)
        for i in range(40):ell(c,x+(r.random()-.5)*270,1480-r.random()**1.7*110,20+r.random()*26,14+r.random()*16,hx('#ffffff',.6*f))
        c.restore()
    return mp('sh',(.62,.58,.68),[(540,1300,560,(.40,.36,.24))]),None
def s_shock(c,u,d,t):
    P(c,bg('r',room),1.25+.05*u,-60);cam(c,1+.2*ss(u/d),540,930);luna(c,540+math.sin(t*37)*1.5,850,2.9,op=1.15,lx=0,ly=0,brow=-.9,mouth='o',la=[(-62,136),(-120,170),(-84,96)],ra=[(62,136),(120,170),(84,96)])
    return mp('sk',(.42,.44,.66),[(540,800,480,(.42,.36,.24))],vig=.7),None
def s_photo(c,u,d,t):
    P(c,bg('r',room),1.3,0,-100);q=T(16)-T(15);z=1+.10*u/d+.55*ss((u-q+.15)/.35);cam(c,z,540,880+190*ss((u-q+.15)/.35));table(c,1240)
    photo(c,540,980,1.35,-.03);plate(c,960,1400,1.0,1,t);candle(c,150,1390,1.4,t,0)
    return mp('ph',(.60,.55,.64),[(540,850,560,(.42,.36,.22))],vig=.6),None
def s_candle(c,u,d,t):
    P(c,bg('r',room),1.25+.02*u,-50);cam(c,1+.10*u/d,540,900);q=T(18)-T(17);m='flat'
    if u>q:m=('o' if int(u*6)%2 and u<q+3.2 else'smile')
    ma(c,540,790,2.6,op=.62 if blink(t,3)>.5 else .1,lx=.1,ly=.7,mouth=m,brow=-.9,tear=(u*.45)%1+.001 if u>.8 else 0,bob=math.sin(t*1.8)*2)
    l=ss((u-.35)/.3);table(c,1420);candle(c,540,1560,1.9,t,l)
    def post(c):
        cam(c,1+.10*u/d,540,900);rad(c,540,1190,520,[(0,hx('#ffb84a',(.36+.05*math.sin(t*13))*l)),(1,hx('#ffb84a',0))]);c.paint()
    return mp('ca',(.48,.42,.56),[(540,1050,560,(.44,.32,.14))],vig=.7),post
def s_sit(c,u,d,t):
    P(c,bg('r',room),1.05+.03*u/d);cam(c,1.04+.12*u/d,540,960);seated(c,t,u,girl=.84*ss((u-.3)/1.0),mm='smile');candle(c,680,1270,.8,t)
    def post(c):
        cam(c,1.04+.12*u/d,540,960);rad(c,540,940,380,[(0,hx('#cfe6ff',.22*ss(u/1.2))),(1,hx('#cfe6ff',0))]);c.paint()
    return wm('w3'),post
def s_look(c,u,d,t):
    P(c,bg('r',room),1.25,40);k=ss((u-.45)/.16);q=T(21)-T(20);cam(c,1+.22*ss(u/d),540,950)
    m='o' if u>q and u<q+1.7 and int(u*7)%2==0 else'flat';leo(c,540,850,2.8,op=1.1 if u<q else blink(t,5),lx=0,ly=.9*(1-k),brow=-.7*k,mouth=m,bob=0);table(c,1560)
    return mp('lk',(.46,.44,.62),[(540,820,520,(.42,.36,.22))],vig=.7),None
def s_end(c,u,d,t):
    c.set_source_rgba(*hx('#12101c'));c.paint();a=ss(u/.35)
    c.save();c.rectangle(0,0,W/2-6,H);c.clip();c.set_source_rgba(*hx('#2f5a45'));c.paint();leo(c,270,1010+60*(1-a),1.75,op=blink(t,2.6),lx=.75,brow=-.6,mouth='flat');c.restore()
    c.save();c.rectangle(W/2+6,0,W,H);c.clip();c.set_source_rgba(*hx('#3a4a7c'));c.paint();c.push_group();luna(c,810,1010+60*(1-a),1.6,op=blink(t,3.3),lx=-.75,brow=-.3,mouth='smile');c.pop_group_to_source();c.paint_with_alpha(.62+.1*math.sin(t*2));c.restore()
    def post(c):
        grad(c,0,150,0,760,[(0,hx('#0d0a14',.96)),(.75,hx('#0d0a14',.8)),(1,hx('#0d0a14',0))]);c.rectangle(0,0,W,760);c.fill()
        c.save();c.translate(540,430);k=back(u/.4);c.scale(k,k);text(c,'¿LEO PUEDE',0,-20,108,'#ffffff',stroke=18);text(c,'VERLA?',0,100,120,'#ff5a4d',stroke=18);c.restore()
        k=back((u-.5)/.35) if u>.5 else 0
        if k>0:
            for x,n,col in((270,'SÍ','#4f9a68'),(810,'NO','#d85a55')):c.save();c.translate(x,1590);c.scale(k,k);rr(c,-122,-74,244,148,74,'#12101c');rr(c,-110,-62,220,124,62,col);text(c,n,0,30,84,'#ffffff');c.restore()
    return mp('end',(.88,.88,.95),vig=.5),post
A=[(0,s_serve),(1,s_wide),(2,s_sad),(3,s_ask),(5,s_leo),(7,s_flour),(8,s_prints),(10,s_follow),(12,s_shoes),(14,s_shock),(15,s_photo),(17,s_candle),(19,s_sit),(20,s_look),(22,s_end)]
ST=[0]+[T(i)-.10 for i,_ in A[1:]]+[TJ['total']]
def chunks():
    out=[]
    for l in LN[:-1]:
        q=l['i'] in(18,21);w=l['x'].upper().split();g=[];cur=[]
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
def hour(t):return '19:58' if t<T(2) else '20:00' if t<T(7)-.1 else '20:03' if t<T(12) else '20:07' if t<T(19)-.1 else '20:09'
def frame(t):
    i=max(k for k in range(len(A)) if ST[k]<=t+1e-6);u=t-ST[i];d=ST[i+1]-ST[i]
    s,c=new();c.save();m,post=A[i][1](c,u,d,t);c.restore()
    a=arr(s);f=cv2.multiply(a[:,:,:3],m,scale=1/255);a[:,:,:3]=f;a[:,:,3]=255;s.mark_dirty()
    if post:c.save();post(c);c.restore()
    if i<len(A)-1:
        h=hour(t);c.select_font_face('CapSans');c.set_font_size(46);w2=c.text_extents(h)[4];c.set_font_size(34);w1=c.text_extents('CENA')[4];w=w1+w2+16+76
        rr(c,540-w/2,192,w,94,47,hx('#1b1722',.78));rr(c,540-w/2,192,w,94,47);c.set_line_width(4);c.set_source_rgba(*hx('#ff5a4d'));c.stroke()
        text(c,'CENA',540-w/2+38,252,34,'#ffffff',al=0);text(c,h,540-w/2+54+w1,256,46,'#ff5a4d',al=0)
        for q in CH:
            if q[0]<=t<q[1]:
                k=.86+.14*back((t-q[0])/.14);c.save();c.translate(540,1330);c.select_font_face('CapSans');c.set_font_size(88);w=c.text_extents(q[2])[4];k*=min(1,960/w);c.scale(k,k)
                text(c,q[2],0,0,88,'#ff5a4d' if q[3] else'#ffffff',stroke=22);c.restore()
    if u<.07 and i in(9,):c.set_source_rgba(1,.3,.2,.35);c.paint()
    return arr(s)[:,:,:3].copy()
