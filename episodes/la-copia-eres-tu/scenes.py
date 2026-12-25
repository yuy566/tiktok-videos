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
def bedroom(bl=14,moon=True):
    s,c=new();c.set_source_rgba(*hx('#d9c3a8'));c.paint()
    for i in range(9):
        for j in range(12):ell(c,60+i*125+(j%2)*60,60+j*120,9,9,hx('#c9a98c',.6))
    rr(c,560,180,400,560,10,'#f4ead9');rr(c,584,204,352,512,4,'#232c55')
    ell(c,850,320,46,46,'#fdf6da')
    for a,b in[(640,280),(720,240),(690,420),(900,460),(620,520)]:ell(c,a,b,4,4,'#ffffff')
    for a,h in[(584,130),(670,190),(770,110),(850,160)]:
        rr(c,a,716-h,84,h,2,'#161c3a');rr(c,a+18,740-h,16,22,1,'#f4c95e');rr(c,a+48,770-h,16,22,1,'#f4c95e')
    line(c,[(760,204),(760,716)],14,'#f4ead9');line(c,[(584,450),(936,450)],14,'#f4ead9')
    for x0,q in((500,1),(1010,-1)):
        c.move_to(x0,140);c.curve_to(x0+q*150,300,x0+q*120,600,x0+q*20,800);c.line_to(x0-q*70,800);c.line_to(x0-q*70,140);c.close_path();c.set_source_rgba(*hx('#5fa39f'));c.fill()
    line(c,[(430,140),(1070,140)],20,'#8a5c3c')
    rr(c,90,260,190,150,4,'#8fb8e8');rr(c,250,440,170,130,4,'#f1d06a')
    c.rectangle(0,1300,W,620);c.set_source_rgba(*hx('#7a4f36'));c.fill()
    for i in range(6):line(c,[(0,1330+i*110),(W,1330+i*110)],4,hx('#5d3a27',.6))
    c.rectangle(0,1270,W,34);c.set_source_rgba(*hx('#f0e3cf'));c.fill()
    return blur(s,bl) if bl else s
def kitchen(bl=16):
    s,c=new();c.set_source_rgba(*hx('#f3d596'));c.paint()
    c.rectangle(0,760,W,520);c.set_source_rgba(*hx('#fbf5e6'));c.fill()
    for i in range(10):line(c,[(i*120,760),(i*120,1280)],4,'#ecd9a8')
    for i in range(5):line(c,[(0,760+i*120),(W,760+i*120)],4,'#ecd9a8')
    for i in range(9):poly(c,[(60+i*120,970),(90+i*120,1000),(60+i*120,1030),(30+i*120,1000)],'#8aa9d6')
    rr(c,40,420,460,24,4,'#8a5636')
    for x,k,h in((80,'#b98155',120),(210,'#d8743f',90),(330,'#4d7fd0',110)):rr(c,x,420-h,80,h,14,k);rr(c,x-4,408-h,88,24,8,'#b23c34')
    rr(c,620,120,400,520,8,'#fff7ea');rr(c,644,144,352,472,4,'#26305c');ell(c,880,260,44,44,'#fdf6da');line(c,[(820,144),(820,616)],12,'#fff7ea')
    for i in range(7):rr(c,610+i*60,100,60,150,26,'#e2747a' if i%2 else '#fff1ec')
    c.rectangle(0,1280,W,640);c.set_source_rgba(*hx('#7b4a30'));c.fill();return blur(s,bl)
def quilt():
    s,c=new();c.set_source_rgba(*hx('#7f97cc'));c.paint()
    for i in range(8):
        for j in range(13):x=i*160+(j%2)*80;y=j*160;poly(c,[(x,y-26),(x+26,y),(x,y+26),(x-26,y)],'#a9bce6')
    return blur(s,8)
def doorwall(light):
    s,c=new();c.set_source_rgba(*hx('#cdb79f'));c.paint();c.rectangle(0,1480,W,440);c.set_source_rgba(*hx('#74492f'));c.fill()
    for i in range(5):line(c,[(0,1500+i*95),(W,1500+i*95)],4,hx('#5d3a27',.6))
    rr(c,250,300,580,1190,8,'#f2e6d2');return s
def wardrobe(open_=0,eyes=None,c=None):
    c.set_source_rgba(*hx('#cdb79f'));c.paint();c.rectangle(0,1500,W,420);c.set_source_rgba(*hx('#74492f'));c.fill()
    for i in range(5):line(c,[(0,1520+i*95),(W,1520+i*95)],4,hx('#5d3a27',.6))
    rr(c,190,250,700,1290,18,'#6b4027');rr(c,160,220,760,64,14,'#84532f');rr(c,230,310,620,1180,4,'#0b0911')
def wdoors(c,o):
    for sx in(0,1):
        w=310*(1-.72*o);x=230 if sx==0 else 850-w;sk=70*o
        a=[(230,310),(230+w,310-sk),(230+w,1490+sk),(230,1490)] if sx==0 else[(850,310),(850-w,310-sk),(850-w,1490+sk),(850,1490)]
        poly(c,a,'#8d5a35');m=18
        q=1 if sx==0 else -1;bx=a[0][0]
        for t0,t1 in((.05,.46),(.52,.95)):
            y=lambda f,xf:310-sk*xf+f*(1180+2*sk*xf)
            pts=[(bx+q*w*.14,y(t0,.14)),(bx+q*w*.86,y(t0,.86)),(bx+q*w*.86,y(t1,.86)),(bx+q*w*.14,y(t1,.14))]
            c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();c.set_line_width(9);c.set_source_rgba(*hx('#6b4027'));c.stroke()
        ell(c,bx+q*w*.92,910,15,15,'#e8bf55')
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
# every scene: f(c,u,d,t) draws; returns (map, post)
def s_mug(c,u,d,t):
    z=1.0+.10*u/d;P(c,bg('k',kitchen),1.08*z);cam(c,z,540,1000)
    rr(c,-200,1330,1500,900,0,'#8a5434');rr(c,-200,1330,1500,26,0,'#a86b45')
    ell(c,570,1385,290,36,hx('#3a2014',.45))
    line(c,[(760,960),(960,980),(760,1210)],46,'#e8e2da')
    c.move_to(300,880);c.line_to(330,1350);c.curve_to(400,1400,700,1400,770,1350);c.line_to(800,880);c.close_path();grad(c,300,0,800,0,[(0,'#fffaf2'),(.6,'#f2ece4'),(1,'#cfc6c2')]);c.fill()
    for y in(1080,1140):line(c,[(313,y),(550,y+44),(788,y)],20,'#7fa3d8')
    ell(c,550,880,250,62,'#e9e2da');ell(c,550,886,226,50,'#fffdf8')
    per=d/3.2;k=int(max(0,u+.35)/per);f=((u+.35)%per)/per
    r=ss((f-.45)/.5)
    if k>0 or f>.45:ell(c,550,888,90+110*r,18+24*r,hx('#4f7fe0',.5*(1-r)));ell(c,550,888,30+k*34+20*r,8+k*7,hx('#6f98ea',.35))
    if f<.45:y=640+(f/.45)**2*245;ell(c,550,y,17,23,'#3f74e0');ell(c,544,y-6,5,7,hx('#ffffff',.8))
    w=math.sin(u*3)*5
    c.save();c.translate(550,600+w*.6);c.rotate(.5)
    line(c,[(20,-560),(60,-330)],150,'#e79aa2');rr(c,-52,-330,104,190,24,'#3f74d8');rr(c,-36,-286,72,86,6,'#ffffff');text(c,'Nº3',0,-232,34,'#2b3a66');rr(c,-30,-150,60,70,10,'#1f2233');poly(c,[(-18,-84),(18,-84),(6,20),(-6,20)],'#c9d8f2')
    for i in range(4):line(c,[(70,-310+i*44),(-44,-300+i*44)],42,SK)
    c.restore()
    return mp('mug',(.60,.55,.66),[(520,700,700,(.42,.32,.12))]),None
def s_plant(c,u,d,t):
    P(c,bg('b',bedroom),1.1+.04*u/d,-20,0);cam(c,1+.05*u/d,540,1000)
    tl=ss(u/.45);rr(c,-100,1400,1300,700,0,'#8a5434');rr(c,-100,1400,1300,28,0,'#a86b45')
    x,y=800,1400
    for a,l in((-.9,210),(-.45,290),(0,320),(.45,280),(.9,200)):
        a2=a+.04*math.sin(t*2+a);X=x+math.sin(a2)*l;Y=y-170-math.cos(a2)*l;line(c,[(x,y-170),(x+math.sin(a2)*l*.3,y-170-l*.6),(X,Y)],14,'#3f8a4f');ell(c,X,Y,34,72,'#58ab62',a2)
    poly(c,[(690,1210),(910,1210),(880,1402),(720,1402)],'#cf6b40');rr(c,676,1186,248,46,10,'#e07d4d');
    hx_,hy=585,980
    girl(c,330,960,1.55,ra=[(66,140),(130,120),(165,60)],lx=.8,ly=.35,op=blink(t),brow=.6,mouth='flat',bob=math.sin(t*4)*2)
    c.save();c.translate(610,1040);c.rotate(1.75*tl);rr(c,-62,-62,124,124,18,'#fffaf2');line(c,[(-62,-10),(62,-10)],10,'#7fa3d8');line(c,[(-62,14),(62,14)],10,'#7fa3d8');line(c,[(-62,-34),(-112,0),(-62,34)],16,'#e8e2da');c.restore()
    if tl>.8:
        f=ss((u-.36)/.3);line(c,[(680,1050),(780,1050),(790,1050+150*f)],24,'#eef2ff')
        if f>.95:ell(c,790,1204,70,14,'#dfe8ff')
    ell(c,585,1050,36,36,SK)
    return mp('pl',NIGHT,[(850,350,520,(.30,.30,.22)),(420,900,500,(.22,.18,.10))]),None
def bed(c,x,y,lookf,**k):
    rr(c,x-560,y-420,1150,300,40,'#7a4a2c');rr(c,x-520,y-110,1100,340,40,'#f1edf4')
    rr(c,x-360,y-190,720,260,90,'#ffffff');c.save();c.translate(x,y-60);c.scale(1.75,1.75);girl_head(c,**k);c.restore()
    br=math.sin(lookf*1.8)*8
    c.move_to(x-600,y+170);c.curve_to(x-300,y+90+br,x+300,y+90+br,x+620,y+170);c.line_to(x+620,y+1100);c.line_to(x-600,y+1100);c.close_path();c.set_source_rgba(*hx('#7f97cc'));c.fill()
    c.move_to(x-600,y+170);c.curve_to(x-300,y+90+br,x+300,y+90+br,x+620,y+170);c.set_line_width(64);c.set_source_rgba(*hx('#dfe6f8'));c.stroke()
    for i in range(7):
        for j in range(4):X=x-520+i*180+(j%2)*90;Y=y+340+j*150+br;poly(c,[(X,Y-24),(X+24,Y),(X,Y+24),(X-24,Y)],'#a9bce6')
def s_bed(c,u,d,t):
    P(c,bg('b',bedroom),1.12,0,-60);cam(c,1.0+.12*u/d,540,1000)
    o=1-ss((u-.75*d*.6)/.45);bed(c,540,1010,t,op=max(0,o),ly=-.3,lx=.2,mouth='flat')
    return mp('bed',NIGHT,[(850,300,600,(.28,.30,.20))]),None
def s_burn(c,u,d,t):
    P(c,bg('q',quilt),1.1);k=ss(u/.4);j=math.sin(t*46)*5*ss(u/.8)
    bighand(c,520+j,1120+(1-k)*500,1.0,None,curl=26*abs(math.sin(t*7)))
    def post(c):
        a=.35+.25*math.sin(t*9);rad(c,520,1140,430,[(0,hx('#ff4a2a',a*ss(u/.8))),(1,hx('#ff4a2a',0))]);c.paint()
    return mp('hand',(.52,.55,.80),[(540,1000,620,(.30,.26,.12))]),post
def s_msg(c,u,d,t):
    P(c,bg('q',quilt),1.1+.03*u);z=1+.12*u/d;cam(c,z,520,1120)
    L=['NO TE','DUERMAS'];r=ss((u-.3)/1.5);bighand(c,520,1120,1.0,L,r,size=100)
    def post(c):
        rad(c,520,1140,380,[(0,hx('#ff4a2a',.22*(1-r)+.05)),(1,hx('#ff4a2a',0))]);c.paint()
    return mp('hand',(.52,.55,.80),[(540,1000,620,(.30,.26,.12))]),post
def s_face(c,u,d,t):
    P(c,bg('b',bedroom),1.15+.03*u,60,0);z=1+.13*u/d;cam(c,z,520,900)
    girl(c,390,900,2.55,la=[(-66,140),(-104,210),(-94,272)],ra=[(66,150),(150,170),(166,70)],lx=.75 if u<1.4 else -.1,ly=.2 if u<1.4 else 0,op=1.12*blink(t,3.4),brow=-.9,mouth='flat' if u<1.4 else 'o',bob=math.sin(t*2)*1.5)
    small_hand(c,390+166*2.55,900+70*2.55-50,2.3,.08,['NO TE','DUERMAS'])
    return mp('face',(.50,.52,.78),[(560,900,520,(.30,.26,.14))]),None
def s_door(c,u,d,t):
    P(c,bg('d',lambda:doorwall(0)),1);z=1+.16*u/d;cam(c,z,540,1300);P(c,bg('d',lambda:0),1)
    rr(c,290,340,500,1150,4,'#8d5a35')
    for y,h in((410,430),(920,470)):rr(c,350,y,380,h,8,'#7a4a2c');rr(c,366,y+16,348,h-32,6,'#8d5a35')
    ell(c,740,930,22,22,'#e8bf55')
    def post(c):
        cam(c,z,540,1300);c.rectangle(292,1474,496,20);c.set_source_rgba(*hx('#ffd98a'));c.fill()
        grad(c,0,1490,0,1800,[(0,hx('#ffcf78',.75)),(1,hx('#ffcf78',0))]);c.move_to(292,1494);c.line_to(788,1494);c.line_to(960,1800);c.line_to(120,1800);c.close_path();c.fill()
        n=min(1,u/1.7);X=900-n*400
        for i in(0,1):
            st=X+i*110+18*math.sin(u*7+i*3.14)
            if 280<st<800:c.save();c.rectangle(292,1400,496,500);c.clip();rr(c,st-38,1472,76,24,4,'#120c12');poly(c,[(st-38,1494),(st+38,1494),(st+70+(st-540)*.3,1790),(st-70+(st-540)*.3,1790)],hx('#120c12',.6));c.restore()
    return mp('door',(.38,.40,.62),[(540,1500,420,(.30,.24,.10))]),post
def s_enter(c,u,d,t):
    P(c,bg('d',lambda:doorwall(0)),1);z=1+.10*u/d;cam(c,z,540,900);P(c,bg('d',lambda:0),1);o=ss(u/.6)
    rr(c,290,340,500,1150,2,'#ffdf9c');w=500*(1-.8*o)
    mom(c,560,760,1.32,op=blink(t,4),ly=.55,lx=-.1,mouth='flat',bob=math.sin(t*2)*1.5)
    poly(c,[(290,340),(290+w,340-60*o),(290+w,1490+60*o),(290,1490)],'#8d5a35')
    def post(c):
        cam(c,z,540,900);rad(c,540,800,900,[(0,hx('#ffcf78',.10*o)),(1,hx('#ffcf78',0))]);c.paint()
        # silueta de la cama en primer plano
    return mp('enter',(.34,.33,.52),[(540,560,360,(.50,.42,.20)),(540,1300,360,(.25,.2,.08))]),post
def s_eyes(c,u,d,t):
    z=1.35+.30*u/d;cam(c,z,540,820);wardrobe(c=c);wdoors(c,.10+.05*ss(u/d))
    def post(c):
        cam(c,z,540,820);op=ss((u-.15)/.25)*blink(t,1.9)
        c.save();c.rectangle(498,300,84,1200);c.clip()
        for x in(520,560):
            rad(c,x,800,40,[(0,hx('#fff6c8',.35*op)),(1,hx('#fff6c8',0))]);c.paint();ell(c,x,800,14,17*max(.05,op),'#fffbe6');ell(c,x,802,6,8*max(.05,op),'#1a1016')
        c.restore()
    return mp('eyes',(.36,.38,.62),[(540,860,420,(.26,.24,.2))]),post
def s_momclose(c,u,d,t):
    P(c,bg('b',bedroom),1.2,-60,0);z=1+.12*u/d;cam(c,z,540,850);talk=T(13)-T(12)
    sp=u-talk;m='smile'
    if 0<sp<1.4 and int(sp*7)%2==0:m='o'
    mom(c,520,820,3.2,op=1,lx=.8,ly=-.05,mouth=m,brow=.5,bob=math.sin(t*2)*2)
    return mp('mc',(.40,.38,.62),[(900,800,520,(.50,.38,.18))],vig=.6),None
def s_open(c,u,d,t):
    z=1.02+.12*u/d;cam(c,z,540,900);wardrobe(c=c);o=ss((u-.1)/(d*.8))
    k=ss((u-d*.55)/.5)
    if k>0:
        c.save();c.rectangle(230,310,620,1180);c.clip();girl(c,540,960,1.35,op=1,lx=0,ly=0,mouth='flat');c.set_source_rgba(.03,.02,.06,1-.38*k);c.paint();c.restore()
    wdoors(c,.12+.88*o)
    def post(c):
        if k>0:
            cam(c,z,540,900)
            for x in(-57,57):ell(c,540+x,992,9,10,hx('#fffbe6',.9*k))
    return mp('open',(.46,.48,.74),[(540,900,520,(.30,.27,.18))]),post
def s_double(c,u,d,t):
    a=T(16)-T(15);b=T(17)-T(15);e=T(18)-T(15);wk=ss(u/.9)
    keys=[(0,1.0,540,960),(a-.12,2.15,540,800),(b-.12,2.0,540,1130),(e-.12,3.6,540,1062)];cur=keys[0]
    z,cx,cy=cur[1:]
    for q in keys[1:]:
        f=ss((u-q[0])/.22);z+=(q[1]-z)*f;cx+=(q[2]-cx)*f;cy+=(q[3]-cy)*f
    z*=1+.03*u;cam(c,z,cx,cy);wardrobe(c=c);wdoors(c,1)
    s=1.35+.2*wk;ell(c,540,800+400*s,190,28,hx('#1a0f0a',.5));girl(c,540,800-math.sin(min(1,u/.9)*9.4)*0,s,op=blink(t,3.1),lx=0,ly=0,mouth='flat' if u<e else 'smile',brow=.3,bob=math.sin(t*3)*1.5)
    return mp('dbl',(.48,.50,.76),[(540,900,560,(.34,.30,.18))]),None
def s_two(c,u,d,t):
    P(c,bg('b',bedroom),1.15+.02*u,-30,0);q=T(20)-T(19);k=ss((u-q+.1)/.3);z=1+.35*k;cam(c,z,540+50*k,960-140*k)
    m='smile'
    if k>.5 and u-q<2.1 and int(u*7)%2==0:m='o'
    mom(c,700,700,1.75,la=[(-72,140),(-150,200),(-170,270)],op=blink(t,3.7),lx=-.6,ly=.5,mouth=m if k>.5 else'smile',bob=math.sin(t*2.2)*2)
    gm='o' if u<1.6 and int(u*7)%2==0 else 'flat'
    girl(c,300,1010,1.45,ra=[(66,140),(110,130),(85,85)],op=blink(t,2.9),lx=.7,ly=-.6,mouth=gm if k<.5 else'smile',bob=math.sin(t*2.6)*2)
    return mp('two',(.50,.48,.70),[(600,800,560,(.36,.28,.14))]),None
def s_raise(c,u,d,t):
    P(c,bg('b',bedroom),1.18,40,0);z=1+.10*u/d;cam(c,z,560,900);r=back((u-.25)/.5)
    hy=300-240*r
    girl(c,430,880,2.6,ra=[(66,150),(140,190-40*r),(170,hy)],lx=0,ly=0,op=1,brow=.5,mouth='flat',bob=math.sin(t*2)*1.5)
    small_hand(c,430+170*2.6,880+hy*2.6-60,2.2,.06,['NO CONFÍES','EN LA DE','LA CAMA'] if r>.5 else None)
    return mp('face',(.50,.52,.78),[(560,900,520,(.30,.26,.14))]),None
def s_msg2(c,u,d,t):
    P(c,bg('b',bedroom),1.2+.02*u,-80,0);cam(c,1+.12*u/d,540,1100)
    bighand(c,560,1110,1.02,['NO CONFÍES','EN LA DE','LA CAMA'],1,flip=-1,size=80,rot=.03*math.sin(t*1.7))
    return mp('hand2',(.60,.58,.78),[(540,1000,620,(.32,.26,.12))]),None
def s_change(c,u,d,t):
    P(c,bg('q',quilt),1.1);q=T(25)-T(24);cam(c,1+.10*u/d,520,1120);f=ss((u-q)/1.3)
    bighand(c,520+math.sin(t*40)*4*f*(f<1),1120,1.0,None,old=['NO TE','DUERMAS'],mix=f,size=100)
    def post(c):rad(c,520,1140,420,[(0,hx('#ff4a2a',.30*f)),(1,hx('#ff4a2a',0))]);c.paint()
    return mp('hand',(.52,.55,.80),[(540,1000,620,(.30,.26,.12))]),post
def s_twist(c,u,d,t):
    P(c,bg('q',quilt),1.15);cam(c,1.12+.30*ss(u/d),520,1120);r=ss(u/1.3)
    bighand(c,520,1120,1.0,['LA COPIA','ERES TÚ'],r,size=98,tcol='#c4160f')
    def post(c):
        rad(c,520,1140,700,[(0,hx('#ff2a1a',.20+.10*math.sin(t*8))),(1,hx('#300000',.45*ss(u/1.2)))]);c.paint()
    return mp('tw',(.42,.36,.50),[(540,1050,520,(.46,.32,.22))],vig=.7),post
def s_end(c,u,d,t):
    c.set_source_rgba(*hx('#12101c'));c.paint();a=ss(u/.35)
    c.save();c.rectangle(0,0,W/2-6,H);c.clip();c.set_source_rgba(*hx('#33427a'));c.paint();girl(c,270,1010+60*(1-a),1.95,op=blink(t,2.6),lx=.5,brow=-.9,mouth='sad');c.restore()
    c.save();c.rectangle(W/2+6,0,W,H);c.clip();c.set_source_rgba(*hx('#5b2733'));c.paint();girl(c,810,1010+60*(1-a),1.95,op=blink(t,3.3),lx=-.5,brow=.8,mouth='smile');c.restore()
    def post(c):
        grad(c,0,150,0,760,[(0,hx('#0d0a14',.96)),(.75,hx('#0d0a14',.8)),(1,hx('#0d0a14',0))]);c.rectangle(0,0,W,760);c.fill()
        c.save();c.translate(540,430);k=back(u/.4);c.scale(k,k);text(c,'¿QUIÉN ES',0,-20,104,'#ffffff',stroke=18);text(c,'LA VERDADERA?',0,96,104,'#ff5a4d',stroke=18);c.restore()
        k=back((u-.5)/.35) if u>.5 else 0
        if k>0:
            for x,n,l,col in((270,'1','LA DE LA CAMA','#7f97cc'),(810,'2','LA DEL ARMARIO','#e06a6a')):
                c.save();c.translate(x,1510);c.scale(k,k);ell(c,0,0,84,84,'#12101c');ell(c,0,0,74,74,col);text(c,n,0,36,100,'#ffffff');text(c,l,0,150,46,'#ffffff',stroke=12);c.restore()
    return mp('end',(.86,.86,.95),vig=.5),post
A=[(0,s_mug),(1,s_plant),(2,s_bed),(3,s_burn),(4,s_msg),(6,s_face),(8,s_door),(9,s_enter),(10,s_eyes),(12,s_momclose),(14,s_open),(15,s_double),(19,s_two),(21,s_raise),(23,s_msg2),(24,s_change),(26,s_twist),(27,s_end)]
ST=[0]+[T(i)-.10 for i,_ in A[1:]]+[TJ['total']]
def chunks():
    out=[]
    for l in LN[:-1]:
        q=l['i'] in(5,10,13,19,20,23,26);w=l['x'].upper().split();g=[];cur=[]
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
def hour(t):
    return '23:00' if t<T(2)-.1 else'23:40' if t<T(3)-.1 else'00:00' if t<T(8) else'00:07' if t<T(15) else '00:12'
def frame(t):
    i=max(k for k in range(len(A)) if ST[k]<=t+1e-6);u=t-ST[i];d=ST[i+1]-ST[i]
    s,c=new();c.save();m,post=A[i][1](c,u,d,t);c.restore()
    a=arr(s);f=cv2.multiply(a[:,:,:3],m,scale=1/255);a[:,:,:3]=f;a[:,:,3]=255;s.mark_dirty()
    if post:c.save();post(c);c.restore()
    if i<len(A)-1:
        h=hour(t);c.select_font_face('CapSans');c.set_font_size(46);w2=c.text_extents(h)[4];c.set_font_size(34);w1=c.text_extents('HORA')[4];w=w1+w2+16+76
        rr(c,540-w/2,192,w,94,47,hx('#1b1722',.78));rr(c,540-w/2,192,w,94,47);c.set_line_width(4);c.set_source_rgba(*hx('#ff5a4d'));c.stroke()
        text(c,'HORA',540-w/2+38,252,34,'#ffffff',al=0);text(c,h,540-w/2+54+w1,256,46,'#ff5a4d',al=0)
        for q in CH:
            if q[0]<=t<q[1]:
                k=.86+.14*back((t-q[0])/.14);c.save();c.translate(540,1330);c.select_font_face('CapSans');c.set_font_size(88);w=c.text_extents(q[2])[4];k*=min(1,960/w);c.scale(k,k)
                text(c,q[2],0,0,88,'#ff5a4d' if q[3] else'#ffffff',stroke=22);c.restore()
    if u<.07 and i in(3,16):c.set_source_rgba(1,.3,.2,.35);c.paint()
    return arr(s)[:,:,:3].copy()
