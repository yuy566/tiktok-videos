# Estilo «cómic de noche»: contorno negro, sombra dura, textura de papel, marco REC. Unidades: 560x995.
import os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'../../engine'))
from draw import *
U=W/560;VH=H/U;K='#140e10';MONO='JetBrains Mono'
def sc(c,col):c.set_source_rgba(*(hx(col) if isinstance(col,str) else col))
def sp(c,p,closed=True):
    n=len(p);g=lambda i:p[i%n] if closed else p[max(0,min(n-1,i))];c.new_path();c.move_to(*p[0])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if closed:c.close_path()
def pl(c,p):
    c.new_path();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
def ink(c,col,lw=4.2,inside=None,line=K):
    q=c.copy_path();sc(c,col);c.fill()
    if inside:c.save();c.append_path(q);c.clip();inside();c.restore()
    c.new_path();c.append_path(q);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(lw);sc(c,line);c.stroke()
def ln(c,p,w,col,smooth=True):
    if smooth and len(p)>2:sp(c,p,False)
    else:c.new_path();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]]
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);sc(c,col);c.stroke()
def tube(c,p,w,col,lw=4.2):ln(c,p,w+2*lw,K);ln(c,p,w,col)
SKN,SHD='#e3b596',(.36,.17,.14,.42)
def el(c,x,y,rx,ry,rot=0):c.new_path();c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();c.close_path()
def ojo(c,x,q,w,h,op,lx,ly,iris,pale=0):
    c.save();c.translate(x,0);el(c,0,4,w*1.25,h*1.45);sc(c,(.25,.1,.12,.16 if not pale else .0));c.fill()
    if pale:rad(c,0,0,w*2,[(0,(.08,.05,.12,.9)),(.55,(.10,.07,.14,.62)),(1,(.1,.07,.14,0))]);c.paint()
    if op<.2:
        sp(c,[(-w,2),(0,-h*.9),(w,2),(0,h*.45)]);sc(c,(.45,.33,.36,.75));c.fill();ln(c,[(-w,2),(0,h*.45),(w,2)],5,K)
        for i in range(-3,4):ln(c,[(i*w*.27,h*.42-abs(i)*2.2),(i*w*.31,h*.42+9-abs(i)*2.2)],2.4,K)
        c.restore();return
    H1=h*op;sp(c,[(-w,3),(-w*.55,-H1*.72),(0,-H1),(w*.55,-H1*.72),(w,3),(w*.5,H1*.62),(0,H1*.8),(-w*.5,H1*.62)]);p=c.copy_path();sc(c,'#dcdad8');c.fill();c.save();c.append_path(p);c.clip()
    r=h*.72;X,Y=lx*w*.42,ly*h*.35;el(c,X,Y,r,r);sc(c,iris);c.fill_preserve();c.set_line_width(2.6);sc(c,K);c.stroke();el(c,X,Y,r*.68,r*.68);sc(c,(1,1,1,.16));c.fill();el(c,X,Y,r*.36,r*.36);sc(c,K);c.fill();el(c,X-r*.38,Y-r*.42,r*.27,r*.27);sc(c,'#ffffff');c.fill();el(c,X+r*.4,Y+r*.4,r*.1,r*.1);sc(c,'#ffffff');c.fill()
    c.rectangle(-w,-H1-2,2*w,H1*.5);sc(c,(.15,.08,.12,.28));c.fill();c.restore()
    ln(c,[(-w-(6 if q<0 else 0),3-(2 if q<0 else 0)),(-w*.55,-H1*.74),(0,-H1-1),(w*.55,-H1*.74),(w+(6 if q>0 else 0),3-(2 if q>0 else 0))],5.4,K);ln(c,[(-w*.6,H1*.6),(0,H1*.82),(w*.6,H1*.6)],1.8,hx(K,.8))
    ln(c,[(-w*.8,-H1*.95),(0,-H1-10),(w*.8,-H1*.95)],1.6,hx(K,.45));c.restore()
def boca(c,m,y,s=1,pale=0):
    c.save();c.translate(0,y);c.scale(s,s);D_='#3a1518'
    if m=='flat':ln(c,[(-32,0),(0,2),(32,0)],3.6,K)
    elif m=='open':sp(c,[(-42,-1),(0,-7),(42,-1),(0,9)]);ink(c,'#ddd6cf',3.4)
    elif m=='o':
        el(c,0,6,20,25);ink(c,D_,3.6,lambda:(el(c,0,26,14,10),sc(c,'#a04a4a'),c.fill()))
    elif m=='smile':ln(c,[(-38,-7),(0,9),(38,-7)],3.8,K);ln(c,[(-43,-10),(-36,-4)],2.6,K);ln(c,[(43,-10),(36,-4)],2.6,K)
    elif m in('grin','sing'):
        d=30 if m=='grin' else 46;c.new_path();c.move_to(-44,-10);c.curve_to(-20,-4,20,-4,44,-10);c.curve_to(34,d,-34,d,-44,-10);c.close_path()
        ink(c,D_,3.8,lambda:(c.rectangle(-50,-14,100,17),sc(c,'#f1ece4'),c.fill(),el(c,0,d*.72,20,11),sc(c,'#b45553'),c.fill()))
    if m in('flat','open'):el(c,0,20,17,4.5);sc(c,(.5,.15,.15,.35));c.fill()
    c.restore()
def cara(c,x,y,s=1,tipo='chico',lx=0,ly=0,op=1,m='open',ceja=0,side=1,rot=0,cuerpo=1,t=0,arms=None):
    """origen: punto medio entre los ojos"""
    T=dict(chico=(142,222,65,40,32,'#6b4a35','#2f7d58'),chica=(126,180,60,46,37,'#4f8a78','#d9803a'),mujer=(140,205,58,37,24,'#6b6f5c','#a8324a'),palido=(128,236,62,42,28,'#7f8a99','#c9c5bd'))[tipo]
    A,Q,ex,ew,eh,ir,ro=T;skin='#a9a5a8' if tipo=='palido' else SKN;hair=dict(chico='#241d20',chica='#5a3526',mujer='#a5602c',palido='#17141c')[tipo]
    shade=(.12,.09,.2,.5) if tipo=='palido' else SHD
    def half(x0,a=shade,top=-400):
        c.rectangle(*( (x0,top,900,2000) if side>0 else(-x0-900,top,900,2000)));sc(c,a);c.fill()
    c.save();c.translate(x,y);c.scale(s,s)
    if arms:
        for p in arms:brazo(c,p,skin)
    sh=1 if tipo!='chica' else .78
    if tipo=='chica':sp(c,[(-150,-60),(-120,-170),(0,-222),(120,-170),(150,-60),(168,120),(176,300),(120,310),(0,250),(-120,310),(-176,300),(-168,120)]);ink(c,'#4a2b20',4.2)
    if tipo=='palido':sp(c,[(-140,-60),(-120,-190),(0,-240),(120,-190),(140,-60),(168,140),(182,480),(-182,480),(-168,140)]);ink(c,hair,4.2)
    if cuerpo:
        S=250*sh;c.new_path();c.move_to(-72,232);c.curve_to(-90,268,-S+30,270,-S,322);c.curve_to(-S-26,400,-S-22,700,-S-24,1100);c.line_to(S+24,1100);c.curve_to(S+22,700,S+26,400,S,322);c.curve_to(S-30,270,90,268,72,232);c.close_path()
        def cl():
            if tipo=='mujer':[(el(c,i*62+(j%2)*31,300+j*62,7,7),sc(c,(1,.85,.75,.55)),c.fill()) for i in range(-6,7) for j in range(12)]
            if tipo=='chica':
                for j in range(12):c.rectangle(-400,300+j*58,800,20);sc(c,(1,.93,.82,.6));c.fill()
            if tipo=='chico':c.rectangle(-400,430,800,54);sc(c,(.95,.9,.75,.75));c.fill()
            half(62,(.05,.03,.12,.42));ln(c,[(-S+42,420),(-S+36,900)],3,hx(K,.7));ln(c,[(S-42,420),(S-36,900)],3,hx(K,.7))
        ink(c,ro,4.6,cl)
    pl(c,[(-64,120),(-66,236),(-92,266),(-40,300),(0,310),(40,300),(92,266),(66,236),(64,120)]) if tipo!='mujer' else pl(c,[(-62,120),(-64,232),(-96,262),(0,410),(96,262),(64,232),(62,120)])
    ink(c,skin,0.1,lambda:(half(24),el(c,0,Q-14,96,46),sc(c,shade),c.fill()))
    for q in(-1,1):ln(c,[(q*66,Q-40),(q*68,232),(q*96,266)],4.2,K)
    ln(c,[(-94,264),(0,408),(94,264)] if tipo=='mujer' else [(-94,264),(-44,304),(0,314),(44,304),(94,264)],7,K,tipo!='mujer')
    c.rotate(rot)
    if tipo in('chico','mujer'):
        for q in(-1,1):sp(c,[(q*(A-6),-26),(q*(A+22),-34),(q*(A+28),8),(q*(A+14),56),(q*(A-8),50)]);ink(c,skin,4,lambda:half(60));ln(c,[(q*(A+4),-10),(q*(A+17),-8),(q*(A+10),34)],2,hx(K,.6))
    if tipo=='mujer':
        el(c,0,-232,66,64);ink(c,hair,4.2,lambda:[ln(c,[(a*math.cos(b/3)*1.0,-232+a*math.sin(b/3)) for b in range(0,18)],2,(.25,.1,.05,.55)) for a in(18,34,50)])
    sp(c,[(-A,-26),(-A+3,60),(-A*.8,Q-66),(-A*.36,Q-8),(0,Q),(A*.36,Q-8),(A*.8,Q-66),(A-3,60),(A,-26),(A*.84,-140),(0,-190),(-A*.84,-140)])
    def ins():
        z=side;pl(c,[(z*A*.62,-200),(z*A*.60,-50),(z*A*.74,20),(z*A*.52,84),(z*A*.60,130),(z*A*.34,Q+6),(z*300,Q+6),(z*300,-200)]);sc(c,shade);c.fill();el(c,0,Q+2,66,22);sc(c,shade);c.fill()
        if tipo=='chica':
            for q in(-1,1):el(c,q*76,62,28,17);sc(c,(.93,.4,.38,.42));c.fill()
        if tipo=='palido':
            for q in(-1,1):sp(c,[(q*70,70),(q*118,40),(q*100,140),(q*64,170)]);sc(c,(.1,.08,.18,.35));c.fill()
    ink(c,skin,4.8,ins)
    # nariz
    pl(c,[(side*5,-14),(side*20,58),(side*2,68)]);sc(c,shade);c.fill();k=.72 if tipo=='chica' else 1
    for q in(-1,1):ln(c,[(q*20*k,56),(q*23*k,68),(q*12*k,73)],2.8,hx(K,.85));el(c,q*8*k,72,5*k,2.8);sc(c,hx(K,.8));c.fill()
    el(c,0,95 if tipo!='chica' else 88,24*k,5.5);sc(c,(shade[0],shade[1],shade[2],.32));c.fill()
    for q in(-1,1):
        ojo(c,q*ex,q,ew,eh,op,lx,ly,ir,tipo=='palido');b=-ceja*13;by=-eh-19
        if tipo!='palido':
            c.save();pl(c,[(q*(ex-ew*.86),by-b),(q*(ex+4),by-9-b*.2),(q*(ex+ew*1.02),by+5+b*.4),(q*(ex+2),by+1-b*.2)]);sc(c,hair if tipo!='mujer' else'#6b3a1c');c.fill_preserve();c.set_line_width(2.5);c.stroke();c.restore()
    boca(c,m,132 if tipo!='chica' else 118,1 if tipo!='chica' else .85)
    if tipo=='palido':
        for q in(-1,1):ln(c,[(q*30,62),(q*56,110),(q*52,150)],2.6,hx(K,.5))
    # pelo delantero
    st=(1,.8,.65,.16)
    def mech(cx,cy,n,R,L):
        for i in range(n):
            a=math.pi*(1.04+.92*i/(n-1));ln(c,[(cx+math.cos(a)*R*.12,cy+math.sin(a)*R*.4),(cx+math.cos(a)*R*.55,cy+math.sin(a)*R*.72),(cx+math.cos(a)*R*.98,cy+math.sin(a)*R*.7)],2,st)
    if tipo=='chico':
        pl(c,[(-146,8),(-172,-86),(-160,-130),(-166,-172),(-126,-196),(-112,-232),(-66,-236),(-30,-268),(4,-240),(62,-262),(78,-226),(128,-214),(134,-172),(172,-142),(160,-100),(164,-60),(146,6),(134,-40),(112,-104),(88,-76),(62,-112),(30,-70),(6,-96),(-22,-54),(-52,-92),(-76,-46),(-100,-84),(-122,-34)])
        ink(c,hair,5,lambda:(mech(0,-120,22,170,70),el(c,-62,-182,54,17,-.42),sc(c,(1,1,1,.2)),c.fill()))
    if tipo=='chica':
        for q in(-1,1):sp(c,[(q*118,-90),(q*152,-30),(q*166,120),(q*170,310),(q*140,250),(q*124,140),(q*116,20)]);ink(c,hair,4.2,lambda:(ln(c,[(q*142,-20),(q*152,240)],2,st),half(100,(.1,.02,.05,.35))))
        pl(c,[(-142,-20),(-146,-96),(-116,-172),(-60,-212),(0,-222),(60,-212),(116,-172),(146,-96),(142,-20),(118,-54),(96,-42),(70,-60),(42,-44),(14,-62),(-14,-46),(-42,-62),(-70,-44),(-96,-60),(-118,-36)])
        ink(c,hair,4.6,lambda:(mech(0,-150,18,140,110),half(92,(.1,.02,.05,.3))))
        c.save();c.translate(86,-128);c.rotate(.2);el(c,0,0,27,23);ink(c,'#ff8f6b',3.4,lambda:[ln(c,[(0,20),(i*11,-22)],2.2,(.5,.12,.1,.7)) for i in range(-2,3)]);c.restore()
    if tipo=='mujer':
        c.new_path();c.move_to(-146,40);c.curve_to(-176,-130,-96,-206,0,-206);c.curve_to(96,-206,176,-130,146,40);c.curve_to(128,-30,112,-130,0,-134);c.curve_to(-112,-130,-128,-30,-146,40);c.close_path()
        ink(c,hair,4.6,lambda:([ln(c,[(0,-206),(i*13,-176+abs(i)*2),(i*19,-60+abs(i)*4)],2,(.95,.65,.35,.4) if i%2 else(.3,.12,.05,.4)) for i in range(-9,10)],half(96,(.2,.05,.05,.3))))
        for q in(-1,1):el(c,q*(A+15),76,9,9);ink(c,'#e9c04a',3)
    if tipo=='palido':
        for q in(-1,1):sp(c,[(0,-234),(q*70,-214),(q*136,-130),(q*150,40),(q*166,300),(q*128,330),(q*104,160),(q*112,0),(q*70,-120),(q*10,-190)]);ink(c,hair,4,lambda:[ln(c,[(q*20,-210),(q*(90+i*12),-90),(q*(112+i*12),300)],1.8,(.6,.65,.9,.2)) for i in range(4)])
    c.restore()
def brazo(c,p,skin=SKN,mano=1):
    """brazo levantado con la mano abierta: p = hombro, codo, muñeca"""
    tube(c,p,46,skin);x,y=p[-1];a=math.atan2(p[-1][1]-p[-2][1],p[-1][0]-p[-2][0])+math.pi/2
    c.save();c.translate(x,y);c.rotate(a);F=[(-24,-20,-38,-84),(-8,-26,-13,-102),(10,-26,14,-100),(26,-18,38,-80),(28,8,66,-26)]
    for lw,col in((27,K),(18.5,skin)):
        for x0,y0,x1,y1 in F:ln(c,[(x0,y0),(x1,y1)],lw,col)
        if lw>20:el(c,0,2,39,38);sc(c,K);c.fill()
    el(c,0,2,35,34);sc(c,skin);c.fill();c.rectangle(-21,20,42,40);sc(c,skin);c.fill()
    for x0,y0,x1,y1 in F[:4]:el(c,x0+(x1-x0)*.96,y0+(y1-y0)*.96,5.5,8);sc(c,'#f0d6cb');c.fill()
    ln(c,[(-20,0),(0,8),(20,-4)],2,hx(K,.35));c.restore()
def puno(c,x,y,s=1,rot=0,flip=1,item=None,brazo_=1,manga=None):
    """puño visto de frente agarrando algo"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s)
    if brazo_:
        c.new_path();c.move_to(-88,20);c.curve_to(-84,90,-64,150,-66,230);c.line_to(-78,1100);c.line_to(78,1100);c.line_to(70,230);c.curve_to(72,150,96,110,100,40);c.close_path()
        ink(c,SKN,4.6,lambda:(c.rectangle(30,0,200,1200),sc(c,SHD),c.fill()))
        if manga:pl(c,[(-86,330),(86,330),(100,1100),(-100,1100)]);ink(c,manga,4.6,lambda:(c.rectangle(30,300,200,1200),sc(c,(.05,.03,.12,.42)),c.fill()))
    if item:item()
    for i,(X,dy) in enumerate(((-62,8),(-6,-10),(50,-4),(100,16))):
        rr(c,X-27,-84+dy,54,148 if i<3 else 128,26);ink(c,SKN,4.2,lambda:(c.rectangle(X+13,-100,40,260),sc(c,(.36,.17,.14,.26)),c.fill()))
        ln(c,[(X-15,-22+dy),(X,-17+dy),(X+15,-22+dy)],2,hx('#7a4a3a',.8));rr(c,X-14,24+dy-(18 if i==3 else 0),28,32,11);ink(c,'#ecd0c6',2.2,None,'#8a5a4a')
    c.save();c.translate(58,108);c.rotate(-.1);rr(c,-78,-29,160,58,28);ink(c,SKN,4.4);rr(c,-68,-15,34,30,12);ink(c,'#ecd0c6',2.2,None,'#8a5a4a');c.restore();c.restore()
# ---------- acabado ----------
def _tex():
    r=np.random.default_rng(5);t=np.zeros((H,W),np.float32)
    for q,g in((5,.035),(11,.03),(26,.024),(70,.014)):t+=cv2.resize(r.normal(size=(int(q*H/W),q)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*g
    f=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),1.3);t+=f/f.std()*.018
    return t
TEX=_tex();MM={}
def acabado(c,n,base,luces=(),vig=.55):
    """textura + luz + viñeta multiplicadas sobre lo dibujado (cambiar n si cambian los parámetros)"""
    if n not in MM:
        y,x=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4/U;m=np.ones(x.shape+(3,),np.float32)*np.array(base,np.float32)
        for lx,ly,r,col in luces:m+=np.exp(-((x-lx)**2+(y-ly)**2)/(r*r))[...,None]*np.array(col,np.float32)
        d=((x-280)/420)**2+((y-470)/620)**2;m*=(1-vig*np.clip(d,0,1.3)/1.3)[...,None];m*=(1-.5*np.clip((y-640)/360,0,1))[...,None]
        m=cv2.resize(m,(W,H))*(1+TEX[...,None]);MM[n]=(np.clip(m,0,1)*255).astype(np.uint8)[...,::-1].copy()
    s=c.get_target();a=arr(s);a[:,:,:3]=cv2.multiply(a[:,:,:3],MM[n],scale=1/255);s.mark_dirty()
def lienzo():
    s,c=new();c.scale(U,U);return s,c
BGS={}
def fondo(c,n,fn,bl,z=1,dx=0,dy=0):
    if n not in BGS:
        s,q=lienzo();fn(q);BGS[n]=blur(s,bl) if bl else s
    c.save();c.translate(280+dx,VH/2+dy);c.scale(z/U,z/U);c.translate(-W/2,-H/2);c.set_source_surface(BGS[n],0,0);c.get_source().set_extend(C.EXTEND_PAD);c.paint();c.restore()
def luz(c,x,y,r,col,a):
    rad(c,x,y,r,[(0,hx(col,a)),(1,hx(col,0))]);c.paint()
def hud(c,t,der,hora,rojo=0):
    c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(3.6);sc(c,(1,1,1,.92))
    for x,y,a,b in((28,36,1,1),(532,36,-1,1),(28,853,1,-1),(532,853,-1,-1)):c.new_path();c.move_to(x,y+b*70);c.line_to(x,y);c.line_to(x+a*70,y);c.stroke()
    for o,k in((1.6,(0,0,0,.6)),(0,'#ffffff')):
        text(c,'REC',53+o,85+o,25,k,MONO,al=0);text(c,'PUBLICIDAD',53+o,116+o,20,k,MONO,al=0);text(c,hora,53+o,830+o,23,k,MONO,al=0)
        text(c,der,507+o,84+o,23,k if not rojo or o else'#ff5147',MONO,al=1)
    if t%1<.6:el(c,121,76,8,8);sc(c,'#e8222e');c.fill()
def negra(c,s,x,y,size,col,al=.5):
    """letra muy gruesa con borde fino oscuro y sombra"""
    for o,st,k in((3,9,(0,0,0,.35)),(0,8.5,(.07,.05,.07,1)),(0,3,None)):
        c.select_font_face('CapSans');c.set_font_size(size);e=c.text_extents(s)[4];c.move_to(x-e*al,y+o);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(st*size/42);sc(c,k or col);c.stroke()
    c.move_to(x-e*al,y);sc(c,col);c.show_text(s);c.new_path()
def sub(c,t,items):
    for a,b,s,col in items:
        if a<=t<b:
            k=.9+.1*back((t-a)/.12);c.save();c.translate(280,706);c.select_font_face('CapSans');c.set_font_size(42);k*=min(1,480/c.text_extents(s)[4]);c.scale(k,k);negra(c,s,0,0,42,{'w':'#ffffff','r':'#f0303a','y':'#ffd23e'}[col]);c.restore()
def etiqueta(c,s,x,y,col='#ffd23e',tc=K,rot=-.03,size=23):
    c.save();c.translate(x,y);c.rotate(rot);c.select_font_face('CapSans');c.set_font_size(size);w=c.text_extents(s)[4]+26;rr(c,-w/2+2,-size*.8+3,w,size*1.55,4,(0,0,0,.35));rr(c,-w/2,-size*.8,w,size*1.55,4,col);text(c,s,0,size*.33,size,tc);c.restore()
