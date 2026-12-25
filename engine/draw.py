import cairocffi as C, numpy as np, cv2, math, random
W,H=1080,1920
def hx(s,a=1): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
def ss(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def back(x):
    x=min(1,max(0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def new(w=W,h=H):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h); return s,C.Context(s)
def arr(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4)
def blur(s,k):
    a=arr(s); h,w=a.shape[:2]; q=cv2.resize(a,(w//4,h//4),interpolation=cv2.INTER_AREA)
    q=cv2.GaussianBlur(q,(0,0),k/4); a[:]=cv2.resize(q,(w,h),interpolation=cv2.INTER_LINEAR); s.mark_dirty(); return s
def ell(c,x,y,rx,ry,col,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*hx(col) if isinstance(col,str) else col);c.fill()
def rr(c,x,y,w,h,r,col=None):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
    if col: c.set_source_rgba(*(hx(col) if isinstance(col,str) else col));c.fill()
def poly(c,p,col,close=True):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.set_source_rgba(*(hx(col) if isinstance(col,str) else col));c.fill()
def line(c,p,w,col):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);c.set_source_rgba(*(hx(col) if isinstance(col,str) else col))
    c.move_to(*p[0])
    if len(p)==3: x0,y0=p[0];x1,y1=p[1];x2,y2=p[2];c.curve_to(x0+(x1-x0)*.67,y0+(y1-y0)*.67,x2+(x1-x2)*.67,y2+(y1-y2)*.67,x2,y2)
    else: [c.line_to(*q) for q in p[1:]]
    c.stroke()
def grad(c,x0,y0,x1,y1,stops):
    g=C.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgba(o,*(hx(k) if isinstance(k,str) else k)) for o,k in stops];c.set_source(g)
def rad(c,x,y,r,stops):
    g=C.RadialGradient(x,y,0,x,y,r);[g.add_color_stop_rgba(o,*(hx(k) if isinstance(k,str) else k)) for o,k in stops];c.set_source(g)
def text(c,s,x,y,size,col,font='CapSans',stroke=0,sc='#15121c',al=.5):
    c.select_font_face(font);c.set_font_size(size);e=c.text_extents(s);X=x-e[4]*al
    if stroke:
        c.move_to(X,y);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(stroke);c.set_source_rgba(*hx(sc));c.stroke()
    c.move_to(X,y);c.set_source_rgba(*(hx(col) if isinstance(col,str) else col));c.show_text(s);c.new_path();return e[4]
def star(c,x,y,r,col='#e2b13c'):
    poly(c,[(x+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5)) for i in range(10)],col)
SK,SKO='#f0c5a5','#c99372'
def eye(c,x,y,lx,ly,op,r=30,flip=1,iris='#3a2430'):
    if op<.12: line(c,[(x-r*.8,y),(x,y+r*.55),(x+r*.8,y)],7,'#33202a');return
    c.save();c.translate(x,y);c.scale(1,op);ell(c,0,0,r,r*1.12,'#ffffff');c.new_path();c.arc(0,0,r*1.05,0,7);c.clip()
    ell(c,lx*r*.42,ly*r*.42,r*.56,r*.6,iris);ell(c,lx*r*.42+r*.2,ly*r*.42-r*.24,r*.18,r*.18,'#ffffff');c.restore()
    for a in(-.35,.05):line(c,[(x+flip*r*.8,y-r*.7*op),(x+flip*r*(1.2-a*.3),y-r*(1.0-a)*op-4)],5,'#33202a')
def girl_head(c,lx=0,ly=0,op=1,brow=0,mouth='flat',evil=False):
    hair='#30222b'
    c.save();ell(c,0,-8,128,124,hair);rr(c,-128,-20,58,150,24,hair);rr(c,70,-20,58,150,24,hair)
    ell(c,0,22,104,92,SK)
    ell(c,-66,48,20,13,hx('#ee8f80',.6));ell(c,66,48,20,13,hx('#ee8f80',.6))
    c.move_to(-112,24);c.curve_to(-118,-150,118,-150,112,24)
    for x,y in[(92,-14),(76,8),(56,-24),(38,2),(16,-28),(-4,-2),(-24,-28),(-44,4),(-62,-20),(-82,10),(-96,-10)]:c.line_to(x,y)
    c.close_path();c.set_source_rgba(*hx(hair));c.fill()
    line(c,[(-70,-88),(-30,-112),(20,-112)],9,hx('#ffffff',.16))
    eye(c,-42,24,lx,ly,op,27,-1);eye(c,42,24,lx,ly,op,27,1)
    b=brow*11;line(c,[(-62,-18-b*-.4),(-24,-16+b)],8,hair) if 0 else None
    line(c,[(-64,-14-b),(-26,-14+b)],8,'#33202a');line(c,[(64,-14-b),(26,-14+b)],8,'#33202a')
    ell(c,0,46,7,5,'#d99b80')
    if mouth=='flat':line(c,[(-13,72),(13,72)],6,'#8c3b3b')
    if mouth=='o':ell(c,0,74,11,14,'#7a2730')
    if mouth=='smile':line(c,[(-24,66),(0,88),(24,66)],7,'#8c3b3b')
    if mouth=='sad':line(c,[(-14,78),(0,66),(14,78)],6,'#8c3b3b')
    c.restore()
def limb(c,p,w,col,hand=True,hc=SK):
    line(c,p,w,col)
    if hand:ell(c,p[-1][0],p[-1][1],w*.46,w*.46,hc)
def small_hand(c,x,y,s=1,rot=0,txt=None):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for a,l in[(-.38,62),(-.12,72),(.13,70),(.38,58),(1.15,54)]:line(c,[(math.sin(a)*18,-math.cos(a)*18),(math.sin(a)*l,-math.cos(a)*l)],17,SK)
    ell(c,0,0,31,34,SK)
    if txt:
        for i,l in enumerate(txt):text(c,l,0,-8+i*13,13,'#c0281f','Gochi Hand')
    c.restore()
def girl(c,x,y,s,la=None,ra=None,bob=0,**k):
    c.save();c.translate(x,y);c.scale(s,s)
    for sx in(-1,1):
        rr(c,sx*32-24,270,48,120,16,'#35539b');ell(c,sx*36,394,36,18,'#f4f1f4')
    B='#a9bbdc';D='#8ea2c8'
    la=la or[(-66,140),(-104,210),(-94,272)];ra=ra or[(66,140),(104,210),(94,272)]
    c.move_to(-58,100);c.curve_to(-80,110,-94,250,-98,296);c.line_to(98,296);c.curve_to(94,250,80,110,58,100);c.close_path();c.set_source_rgba(*hx(B));c.fill()
    line(c,[(-52,190),(-58,280)],5,D);line(c,[(52,190),(58,280)],5,D);star(c,0,186,30)
    limb(c,la,44,D);limb(c,ra,44,D)
    c.translate(0,bob);girl_head(c,**k);c.restore()
def mom(c,x,y,s,la=None,ra=None,bob=0,op=1,lx=0,ly=0,mouth='smile',brow=0):
    c.save();c.translate(x,y);c.scale(s,s);P='#e79aa2';Q='#d5838d'
    c.move_to(-60,100);c.curve_to(-90,130,-80,300,-130,560);c.line_to(130,560);c.curve_to(80,300,90,130,60,100);c.close_path();c.set_source_rgba(*hx(P));c.fill()
    c.save();c.move_to(-46,130);c.line_to(46,130);c.line_to(54,290);c.line_to(104,530);c.line_to(-104,530);c.line_to(-54,290);c.close_path();c.set_source_rgba(*hx('#fff6ee'));c.fill_preserve();c.clip()
    for i in range(-5,6):line(c,[(i*26,110),(i*26,540)],12,hx('#e58d92',.5))
    for j in range(17):line(c,[(-140,130+j*26),(140,130+j*26)],12,hx('#e58d92',.5))
    c.restore();rr(c,-62,284,124,24,8,'#cf4048')
    c.save();c.translate(0,362);poly(c,[(-22,-8),(0,24),(22,-8)],'#d8434d');ell(c,-11,-10,12.5,12.5,'#d8434d');ell(c,11,-10,12.5,12.5,'#d8434d');c.restore()
    line(c,[(-46,132),(-34,92)],13,'#fff6ee');line(c,[(46,132),(34,92)],13,'#fff6ee')
    limb(c,la or[(-72,140),(-126,220),(-104,300)],46,Q);limb(c,ra or[(72,140),(126,220),(104,300)],46,Q)
    c.translate(0,bob);h='#dcb765';ell(c,-120,40,34,62,h,.5);ell(c,0,0,124,118,h);ell(c,6,22,106,94,SK)
    c.move_to(-112,34);c.curve_to(-116,-110,120,-116,116,30);c.curve_to(90,-30,60,-52,20,-54);c.curve_to(-40,-50,-84,-20,-112,34);c.set_source_rgba(*hx(h));c.fill()
    line(c,[(-66,-76),(-30,-98),(10,-102)],9,hx('#fff3c4',.6))
    eye(c,-38,26,lx,ly,op,27,-1);eye(c,46,26,lx,ly,op,27,1);b=brow*10
    line(c,[(-60,-18-b),(-22,-20+b)],8,'#a57f3b');line(c,[(66,-18-b),(28,-20+b)],8,'#a57f3b')
    ell(c,-62,54,21,13,hx('#ee8f80',.6));ell(c,72,54,21,13,hx('#ee8f80',.6));ell(c,4,50,7,5,'#d99b80')
    if mouth=='smile':line(c,[(-24,70),(4,96),(32,70)],7,'#8c3b3b')
    elif mouth=='o':ell(c,4,80,12,15,'#7a2730')
    else:line(c,[(-12,78),(20,78)],6,'#8c3b3b')
    c.restore()
def bighand(c,x,y,s,lines,rev=1,rot=0,flip=1,old=None,mix=1,sleeve='#a9bbdc',tcol='#b8231c',curl=0,size=92):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s)
    F=[((-140,-120),(-196,-420+curl),84),((-52,-150),(-70,-540+curl),90),((42,-150),(56,-548+curl),92),((132,-130),(172,-470+curl),88)]
    T=((120,110),(262,-10),(356,-150))
    for o,col in((12,SKO),(0,SK)):
        line(c,[(0,150),(0,1000)],236+o,col);rr(c,-196-o/2,-200-o/2,392+o,440+o,110,col)
        for a,b,w in F:line(c,[a,b],w+o,col)
        line(c,T,98+o,col)
    for a,b,w in F:
        for q in(.42,.7):
            px=a[0]+(b[0]-a[0])*q;py=a[1]+(b[1]-a[1])*q;line(c,[(px-20,py),(px,py+5),(px+20,py)],4,hx(SKO,.7))
    line(c,[(-170,-80),(-20,-40),(150,-110)],5,hx(SKO,.75));line(c,[(-176,0),(0,30),(120,-60)],5,hx(SKO,.6));line(c,[(60,-80),(-20,60),(40,220)],5,hx(SKO,.6))
    rr(c,-170,700,340,500,40,sleeve);rr(c,-182,690,364,70,30,'#8ea2c8')
    c.scale(flip,1)
    def wr(L,r,al):
        n=sum(map(len,L));k=r*n
        for i,l in enumerate(L):
            m=int(max(0,min(len(l),math.ceil(k))));k-=len(l)
            if m:
                c.select_font_face('Gochi Hand');c.set_font_size(size);w=c.text_extents(l)[4]
                text(c,l[:m],-w/2-6,(i-(len(L)-1)/2)*size*.98+38,size,hx(tcol,al),'Gochi Hand',al=0)
    if old and mix<1:wr(old,1,1-mix)
    if lines:wr(lines,rev,1)
    c.restore()
