import skia as S, numpy as np, math, random, os
W,H=1920,1080
P=S.Path
def lp(a,b,x):return a+(b-a)*x
def cl(x,a=0,b=1):return max(a,min(b,x))
def ss(x):x=cl(x);return x*x*(3-2*x)
def bk(x):
    x=cl(x);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def C(h,a=1):
    if not isinstance(h,str):return S.Color4f(h[0],h[1],h[2],(h[3] if len(h)>3 else 1)*a)
    h=h.lstrip('#');return S.Color4f(int(h[:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def mix(a,b,x):
    a,b=C(a),C(b);return (lp(a.fR,b.fR,x),lp(a.fG,b.fG,x),lp(a.fB,b.fB,x))
def F(h,a=1,blur=0,add=False):
    p=S.Paint(Color4f=C(h,a),AntiAlias=True)
    if blur:p.setMaskFilter(S.MaskFilter.MakeBlur(S.kNormal_BlurStyle,blur))
    if add:p.setBlendMode(S.BlendMode.kPlus)
    return p
def K(h,w,a=1,blur=0,add=False):
    p=F(h,a,blur,add);p.setStyle(S.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(S.Paint.kRound_Cap);p.setStrokeJoin(S.Paint.kRound_Join);return p
def LG(x0,y0,x1,y1,cs,pos=None,add=False):
    p=S.Paint(AntiAlias=True,Shader=S.GradientShader.MakeLinear([S.Point(x0,y0),S.Point(x1,y1)],[C(*q).toColor() if isinstance(q,tuple) and isinstance(q[0],str) else C(q).toColor() for q in cs],pos))
    if add:p.setBlendMode(S.BlendMode.kPlus)
    return p
def RG(x,y,r,cs,pos=None,add=True):
    p=S.Paint(AntiAlias=True,Shader=S.GradientShader.MakeRadial(S.Point(x,y),r,[C(*q).toColor() if isinstance(q[0],str) and isinstance(q,tuple) else C(q).toColor() for q in cs],pos))
    if add:p.setBlendMode(S.BlendMode.kPlus)
    return p
def glow(c,x,y,r,col,a):
    if a>0.004:c.drawCircle(x,y,r,RG(x,y,r,[(col,a),(col,a*.32),(col,0)],[0,.3,1]))
def el(c,x,y,a,b,p):c.drawOval(S.Rect.MakeLTRB(x-a,y-b,x+a,y+b),p)
def rr(c,x,y,w,h,r,p):c.drawRoundRect(S.Rect.MakeXYWH(x,y,w,h),r,r,p)
def pt(s,*a):
    "camino: 'M x y','C ...','Q','L','Z' en lista plana"
    q=P();i=0;s=s.split()
    while i<len(s):
        k=s[i];i+=1
        n={'M':2,'L':2,'Q':4,'C':6,'Z':0}[k];v=[float(z) for z in s[i:i+n]];i+=n
        if k=='M':q.moveTo(*v)
        elif k=='L':q.lineTo(*v)
        elif k=='Q':q.quadTo(*v)
        elif k=='C':q.cubicTo(*v)
        else:q.close()
    return q
def poly(pts):
    q=P();q.addPoly([S.Point(*p) for p in pts],True);return q
_f={}
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine/fonts/')
def font(n,sz):
    if (n,sz) not in _f:
        fp={'hand':R+'gochi-hand-latin-400-normal.ttf','mono':'/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf','sans':'/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf','med':'/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'}[n]
        if not os.path.exists(fp):fp='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
        _f[n,sz]=S.Font(S.Typeface.MakeFromFile(fp),sz)
    return _f[n,sz]
def tx(c,s,x,y,sz,p,f='sans',al=.5,sp=0):
    ft=font(f,sz)
    if sp:
        ws=[ft.measureText(q)+sp for q in s];X=x-(sum(ws)-sp)*al
        for q,w in zip(s,ws):c.drawString(q,X,y,ft,p);X+=w
        return
    c.drawString(s,x-ft.measureText(s)*al,y,ft,p)
# ---------- texturas
rng=np.random.default_rng(3)
def fbm(w,h,oct=5,b=4):
    import cv2
    o=np.zeros((h,w),np.float32);am=1
    for k in range(oct):
        gx,gy=b*2**k,max(2,b*2**k*h//w);g=rng.random((gy,gx),np.float32);g=np.concatenate([g,g[:,:1]],1)
        o+=am*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);am*=.5
    o-=o.min();return o/o.max()
def img(a):return S.Image.fromarray(np.ascontiguousarray(a),colorType=S.kRGBA_8888_ColorType)
def _fog():
    n=fbm(1024,256,5,4);n=np.clip((n-.32)*1.9,0,1);y=np.sin(np.linspace(0,np.pi,256))[:,None]**.8;a=(n*y*255).astype(np.uint8)
    return S.Image.fromarray(np.dstack([a,a,a,a]),colorType=S.kRGBA_8888_ColorType)
FOG=_fog()
GR=[]
for _ in range(5):
    g=rng.normal(0,1,(540,960));a=np.clip(np.abs(g)*4,0,14).astype(np.uint8);v=np.where(g>0,a,0).astype(np.uint8);GR.append(img(np.dstack([v,v,v,a])))
def fog(c,t,y,h,a,col='#b8cbe0',v=18,s=1.0,off=0):
    if a<=.01:return
    k=C(col);p=S.Paint(ColorFilter=S.ColorFilters.Matrix([k.fR,0,0,0,0, 0,k.fG,0,0,0, 0,0,k.fB,0,0, 0,0,0,a,0]))
    w=2600*s;x=-((t*v+off)%w)
    so=S.SamplingOptions(S.FilterMode.kLinear)
    while x<W+200:
        c.drawImageRect(FOG,S.Rect.MakeXYWH(x,y,w+1,h),so,p);x+=w
# ---------- paletas
PAL={
'noche':dict(sky=['#060a22','#13214f','#35528a'],sea=['#27457c','#0c1838','#050a1c'],hi='#8fb4ee',tint=(.70,.78,1.0),stars=1,fog=0,rim='#7fb0ff'),
'niebla':dict(sky=['#121b31','#2b3d5a','#61788f'],sea=['#4a637c','#1b2b43','#0b1322'],hi='#a9c0d4',tint=(.74,.82,.96),stars=0,fog=.75,rim='#a8c6e8'),
'tormenta':dict(sky=['#04060e','#111a2e','#33415a'],sea=['#2a3b55','#0d1626','#04070f'],hi='#90a6c4',tint=(.66,.74,.94),stars=0,fog=.35,rain=1,rim='#8db4e8'),
'alba':dict(sky=['#3c4c8c','#e08d86','#ffdca0'],sea=['#f0b28f','#5a659a','#22335f'],hi='#ffe6bd',tint=(1.0,.93,.90),stars=.15,fog=.15,rim='#ffd09a',sun=1),
'dia':dict(sky=['#3f8fc9','#93cde6','#eef6ea'],sea=['#5fb0c8','#2478a0','#114a73'],hi='#ffffff',tint=(1,1,1),stars=0,fog=0,rim='#fff6d8'),
'tarde':dict(sky=['#2a2966','#b5517a','#ffb06a'],sea=['#e58a6c','#583a70','#221c47'],hi='#ffd2a0',tint=(1.0,.88,.84),stars=.3,fog=0,rim='#ffb070',sun=1),
'recuerdo':dict(sky=['#0d1430','#33406e','#7c86a8'],sea=['#5c6a92','#232d50','#0f1530'],hi='#c5cfe8',tint=(.82,.84,.98),stars=0,fog=.7,rim='#c9d4f4'),
}
_st=random.Random(5);STARS=[(_st.random()*W*1.2-200,_st.random()**1.3*620-60,_st.random()**3*2.4+.7,_st.random()*6) for _ in range(230)]
_dr=random.Random(8);RAIN=[(_dr.random(),_dr.random(),.6+_dr.random()*.8) for _ in range(230)]
def cielo(c,t,m,hz=620,extra=0):
    q=PAL[m];c.drawRect(S.Rect.MakeLTRB(-60,-60,W+60,hz+6),LG(0,-60,0,hz,q['sky'],[0,.62,1]))
    if q['stars']:
        for x,y,r,f in STARS:
            if y<hz-40:c.drawCircle(x,y,r,F('#dfeaff',q['stars']*(.45+.45*math.sin(t*1.7+f*3))*cl((hz-y)/260)))
        if m=='noche':
            glow(c,1500,190,330,'#9db9ff',.30);c.drawCircle(1500,190,52,F('#f3efdc'));c.drawCircle(1484,180,9,F('#d8d3bd'));c.drawCircle(1518,206,13,F('#dcd7c2'));c.drawCircle(1505,166,6,F('#d8d3bd'))
    if q.get('sun'):glow(c,1300,hz-10,760,'#ffb56a',.75);c.save();c.clipRect(S.Rect.MakeLTRB(-400,-400,W+400,hz));c.drawCircle(1300,hz-8,74,F('#fff2cf'));c.restore()
    if m in('dia','alba','tarde'):
        fog(c,t,60,300,.55,'#ffffff' if m=='dia' else '#ffc9b0',10);fog(c,t,250,220,.4,'#ffffff' if m=='dia' else '#ff9f90',16,1,900)
    else:fog(c,t,-40,420,.28,'#5c76a8' if m!='tormenta' else '#3d4a63',14 if m!='tormenta' else 50,1.1,500)
def rayo(t,ts):
    "intensidad de relampago"
    return max([0]+[(1 if (t-q)<.07 else .15 if (t-q)<.13 else math.exp(-(t-q-.13)*5)) for q in ts if 0<=t-q<1.4])
def punto(c,x,y,on,col='#ffd98a',s=1,fogd=0):
    if on<=0:return
    glow(c,x,y,150*s*(1+fogd),col,.55*on*(1-.4*fogd));glow(c,x,y,46*s,col,.9*on*(1-.6*fogd));c.drawCircle(x,y,6.5*s,F('#fffbe8' if col!='#5dffb0' else '#12e88a',on*(1-.5*fogd)))
    for i in range(7):
        yy=y+18*s+i*17*s;c.drawLine(x-(22-i*2)*s,yy,x+(22-i*2)*s,yy,K(col,4*s,.42*on*(1-i/8)*(1-.5*fogd),2,True))
def agua(c,t,m,hz=620,amp=1,yb=1080,n=10,boat=None,luces=()):
    q=PAL[m];c.drawRect(S.Rect.MakeLTRB(-60,hz,W+60,min(yb+400,1200)),LG(0,hz,0,1080,q['sea'],[0,.42,1]))
    if q.get('sun'):
        for i in range(16):
            yy=hz+8+i*i*1.7;w=(120-i*3)*(.7+.3*math.sin(t*2+i*2));c.drawLine(1300-w,yy,1300+w,yy,K('#fff0c4',3+i*.35,.5*(1-i/17),1.5,True))
    if m=='noche':
        for i in range(16):
            yy=hz+8+i*i*1.7;w=(70+i*3)*(.6+.4*math.sin(t*1.8+i*2));c.drawLine(1500-w,yy,1500+w,yy,K('#dfe8ff',3+i*.3,.3*(1-i/17),1.5,True))
    for l in luces:punto(c,*l[:3],**l[3])
    st=(3.2 if m=='tormenta' else 1)*amp
    for i in range(n):
        u=(i+1)/n;y0=hz+10+(yb-hz)*u**1.75;A=(2+15*u*u)*st;L=lp(120,620,u);sp=(30+70*u)*(1.7 if m=='tormenta' else 1);d=1 if i%2 else -1
        if boat and i==boat['i']:boat['f'](c,boat['x'],y0+math.sin(t*1.3)*A*.8-4,math.sin(t*1.1+.6)*.05*st)
        pts=[];x=-80
        while x<=W+100:
            a=(x+d*t*sp+i*313)/L*6.283;pts.append((x,y0+A*(math.sin(a)+.45*math.sin(a*2.3+i+t*.7)+(.35*math.sin(a*.37-t))) ));x+=20
        col=mix(q['sea'][0],q['sea'][1],cl(u*2)) if u<.5 else mix(q['sea'][1],q['sea'][2],u*2-1)
        w=poly(pts+[(W+440,yb+420),(-420,yb+420)]);c.drawPath(w,F(col,.82))
        ln=P();ln.addPoly([S.Point(*z) for z in pts],False);c.drawPath(ln,K(q['hi'],1.2+2.4*u,.10+.16*u*(1.6 if m=='tormenta' else 1)))
def lluvia(c,t,k=1,sl=.28):
    p=K('#c4d8f4',2.2,.32*k);q=P()
    for x,y,v in RAIN:
        yy=((y+t*2.1*v)%1)*1400-200;xx=(x*2300-100-yy*sl)%2300-150;q.moveTo(xx,yy);q.lineTo(xx-15*v,yy+58*v)
    c.drawPath(q,p)
# ---------- faro
def faro(c,x,y,s,t,m,on=1,ang=None,win=1,col='#c8433f'):
    "x,y = base de la torre"
    c.save();c.translate(x,y);c.scale(s,s);n=m in('dia','alba','tarde');T=PAL[m]['tint'];d=1 if n else .5
    k=lambda h:(lambda q:(q.fR*T[0]*d,q.fG*T[1]*d,q.fB*T[2]*d))(C(h))
    # isla
    c.drawPath(pt('M -620 130 C -560 20 -430 10 -340 -10 C -280 -40 -200 -34 -120 -36 C 40 -44 150 -30 240 0 C 330 20 470 40 560 140 L 620 230 L -680 230 Z'),LG(0,-40,0,230,[k('#5d6b63'),k('#2e3742')]))
    c.drawPath(pt('M -560 90 C -480 20 -330 0 -200 -30 C -60 -46 90 -42 220 -4 C 100 10 -100 0 -240 26 C -340 40 -440 50 -560 90 Z'),F(k('#7d9a68'),.8))
    for a,b,w,h in[(-470,110,90,60),(-300,120,120,70),(-80,130,150,74),(160,120,130,70),(360,110,120,66)]:
        c.drawPath(poly([(a,b+h),(a+w*.2,b),(a+w*.7,b-14),(a+w,b+h)]),F(k('#46525c')));c.drawPath(poly([(a+w*.2,b),(a+w*.7,b-14),(a+w*.55,b+h*.5)]),F(k('#6c7a80')))
    # casa
    c.drawPath(poly([(-330,-20),(-330,-150),(-120,-150),(-120,-24)]),LG(-330,0,-120,0,[k('#e6dccb'),k('#a99f98')]));c.drawPath(poly([(-356,-146),(-300,-226),(-150,-226),(-96,-146)]),F(k('#7a3c3c')));rr(c,-196,-262,30,60,3,F(k('#8a5a50')))
    for i in range(4):c.drawLine(-345+i*8,-164-i*17,-104-i*10,-164-i*17,K(k('#5e2c30'),3,.6))
    for wx in(-296,-216):
        if win:glow(c,wx+24,-88,110,'#ffb856',.5*win)
        rr(c,wx,-114,48,52,4,F('#ffd07a' if win else k('#46586b')));c.drawLine(wx+24,-114,wx+24,-62,K(k('#6b4a3c'),4));c.drawLine(wx,-88,wx+48,-88,K(k('#6b4a3c'),4))
    # torre
    tw=lambda yy:lp(86,50,(-yy)/640)
    tr=poly([(-86,0),(-50,-640),(50,-640),(86,0)]);c.drawPath(tr,LG(-86,0,86,0,[k('#fff6ea'),k('#e6dcd4'),k('#837f90')],[0,.45,1]));c.save();c.clipPath(tr,True)
    for i in(0,2,4):y0=-40-i*122;c.drawPath(poly([(-100,y0),(100,y0-26),(100,y0-148),(-100,y0-122)]),LG(-86,0,86,0,[k(col),k('#a83036'),k('#5e1c2c')],[0,.45,1]))
    c.restore()
    for yy in(-210,-380,-540):rr(c,-13,yy,26,42,12,F('#ffcf78' if win else k('#3a4658')))
    rr(c,-24,-72,48,74,20,F(k('#4c3226')));c.drawCircle(12,-34,3.5,F('#e8c46a'))
    # galeria y linterna
    rr(c,-78,-664,156,26,5,F(k('#3a3f52')));gl=poly([(-46,-664),(-46,-762),(46,-762),(46,-664)]);c.drawPath(gl,LG(0,-762,0,-664,[('#fff0b8',.95),('#ffcf6a',.95)]) if on>.05 else F(k('#526478')))
    c.drawCircle(0,-712,20,F('#ffffff',on))
    for xx in(-46,-16,16,46):c.drawLine(xx,-664,xx,-762,K(k('#2a2e40'),5))
    c.drawPath(pt('M -58 -760 C -50 -812 -20 -826 0 -832 C 20 -826 50 -812 58 -760 Z'),LG(-58,0,58,0,[k('#c8433f'),k('#5e1c2c')]));c.drawLine(0,-832,0,-866,K(k('#2a2e40'),6));c.drawCircle(0,-868,7,F(k('#2a2e40')))
    c.drawLine(-76,-690,76,-690,K(k('#2a2e40'),4))
    for xx in range(-74,80,21):c.drawLine(xx,-690,xx,-664,K(k('#2a2e40'),3))
    if on>.02 and not m=='dia':
        a=t*.75 if ang is None else ang
        for o in(0,math.pi):
            q=math.cos(a+o);f=math.sin(a+o);L=2700*q;h=70+240*abs(f);al=on*(.34+.25*max(0,f))*(1.35 if m in('niebla','tormenta','recuerdo') else 1)*(.4 if n else 1)
            if abs(q)>.04:
                c.drawPath(poly([(0,-722),(L,-712-h),(L,-712+h),(0,-702)]),LG(0,0,L,0,[('#ffeeb0',al),('#ffdf94',al*.35),('#ffdf94',0)],[0,.35,1],True))
        ff=max(0,math.sin(a),math.sin(a+math.pi)) if 0 else abs(math.sin(a))**6
        glow(c,0,-712,320+500*ff,'#ffdc8a',on*(.6+.35*ff))
    c.restore()
def barco(c,x,y,s,t,m,rot=0,rojo=1,luz=0,name=True):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s);T=PAL[m]['tint'];d=1 if m in('dia','alba','tarde') else .5
    k=lambda h:(lambda q:(q.fR*T[0]*d,q.fG*T[1]*d,q.fB*T[2]*d))(C(h))
    c.drawLine(40,-150,40,-420,K(k('#6b4b38'),10));c.drawLine(40,-400,-190,-120,K(k('#c9c2b4'),3));c.drawLine(40,-400,250,-110,K(k('#c9c2b4'),3))
    rr(c,-110,-215,170,130,10,LG(-110,0,60,0,[k('#fbf3e6'),k('#a7a3ad')]));rr(c,-126,-232,202,24,8,F(k('#c8433f')))
    for a in(-92,-34,22):rr(c,a,-190,42,44,6,F('#ffd78a' if luz else k('#7fb4c8')))
    if luz:glow(c,-30,-170,190,'#ffc560',.6*luz)
    h=pt('M -250 -100 C -120 -80 120 -80 290 -132 C 270 -40 220 40 170 56 L -190 56 C -230 20 -250 -40 -250 -100 Z');c.drawPath(h,LG(0,-110,0,60,[k('#3f86a8'),k('#1d4866')]))
    c.save();c.clipPath(h,True);c.drawRect(S.Rect.MakeLTRB(-260,14,300,70),F(k('#b03a3a')));c.restore()
    c.drawPath(pt('M -250 -100 C -120 -80 120 -80 290 -132'),K(k('#fbf3e6'),12))
    if name:tx(c,'SANTA LUCÍA',10,-12,38,F(k('#fbf3e6')),'sans',sp=3)
    if rojo>0:glow(c,40,-428,230,'#ff4a3a',.8*rojo);c.drawCircle(40,-428,10,F('#ffd0c0',rojo))
    c.restore()
def bote(c,x,y,s,m,rot=0):
    c.save();c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s);T=PAL[m]['tint'];k=lambda h:(lambda q:(q.fR*T[0]*.92,q.fG*T[1]*.92,q.fB*T[2]*.92))(C(h))
    c.drawPath(pt('M -250 -70 C -150 -110 150 -110 250 -76 C 160 -50 -150 -50 -250 -70 Z'),F(k('#5a3a2a')));rr(c,-120,-92,40,34,4,F(k('#9a6a48')));rr(c,60,-92,40,34,4,F(k('#9a6a48')))
    h=pt('M -256 -72 C -150 -44 160 -44 256 -80 C 236 0 190 40 140 48 L -150 48 C -200 36 -240 0 -256 -72 Z');c.drawPath(h,LG(0,-80,0,50,[k('#e9dfcc'),k('#a08c80')]))
    c.drawPath(pt('M -246 -40 C -140 -16 150 -16 246 -46'),K(k('#3f86a8'),14));c.drawPath(pt('M -220 0 C -130 20 140 20 220 -6'),K(k('#8a7668'),4));c.drawPath(pt('M -256 -72 C -150 -44 160 -44 256 -80'),K(k('#c49a6c'),12));c.restore()
# ---------- escenario exterior completo
def mar(c,t,m,isla=(620,700,.72),on=1,norte=0,sur=0,bt=None,ray=0,hz=620,amp=1,ang=None,win=1,fogk=1,nx=1560,ns=1,bn=5):
    if bt:bn=10
    q=PAL[m];cielo(c,t,m,hz)
    L=[]
    if norte>0:L.append((nx,hz-6,norte,dict(col='#ffe1a0',s=ns,fogd=q['fog']*.7*fogk)))
    if sur>0:L.append((1700,hz-4,sur,dict(col='#5dffb0',s=1.1 if m=='alba' else .8)))
    B=None
    if bt:B=dict(i=bt.get('i',5),x=bt['x'],f=lambda c,x,y,r:barco(c,x,y-34*bt['s'],bt['s'],t,m,r,bt.get('rojo',1),bt.get('luz',0),bt['s']>.25))
    agua(c,t,m,hz,amp,1080,bn,B,L)
    if isla:faro(c,*isla,t,m,on,ang,win)
    if isla:
        y=isla[1]+isla[2]*175;A=5*amp*(3 if m=='tormenta' else 1);pts=[(x,y+A*math.sin(x/90+t*1.5)+A*.6*math.sin(x/41-t*2)) for x in range(-420,W+440,16)]
        c.drawPath(poly(pts+[(W+440,1500),(-420,1500)]),LG(0,y,0,1080,[mix(q['sea'][1],q['sea'][0],.35),q['sea'][2]]))
        l=P();l.addPoly([S.Point(*z) for z in pts],False);c.drawPath(l,K(q['hi'],3,.35))
        for i in range(3):
            pp=[(a[0],a[1]+45+i*70+8*math.sin(a[0]/130+i*2+t)) for a in pts];l=P();l.addPoly([S.Point(*z) for z in pp],False);c.drawPath(l,K(q['hi'],2.5,.12))
    f=q['fog']*fogk;fc='#9fb4cc' if m!='alba' else '#ffd9c0'
    if m=='tormenta':fc='#6f829c'
    fog(c,t,330,430,f*.9,fc,26,1,300);fog(c,t,560,520,f*.75,fc,44,1.25,1500)
    if ray>0:c.drawPaint(F('#cfe0ff',ray*.45,add=True))
    if q.get('rain'):lluvia(c,t)
# ---------- personajes
KD={
'nora':dict(sk='#f2c4a0',sh='#d99a7c',hr='#33212b',hh='#5b3a44',cl='#d9583c',cd='#a93c30',eye=1.0,iris='#5a3a22',pant='#2f4468'),
'nora43':dict(sk='#eebd98',sh='#cf9075',hr='#33212b',hh='#5b3a44',cl='#8e3a34',cd='#64262a',eye=.86,iris='#5a3a22',pant='#26334f'),
'abuelo':dict(sk='#e9b594',sh='#c78670',hr='#e8e6e2',hh='#ffffff',cl='#2c4468',cd='#1c2d4a',eye=.68,iris='#3a5a78',pant='#3b3a40'),
'martin':dict(sk='#dfa57e',sh='#b87a5c',hr='#33212b',hh='#5b3a44',cl='#f0b429',cd='#c08418',eye=.78,iris='#5a3a22',pant='#33405a'),
}
def ojo(c,x,y,r,lx,ly,op,iris,sk,sh,lash):
    if op<.15:c.drawPath(pt(f'M {x-r} {y+2} Q {x} {y+r*.55} {x+r} {y+2}'),K('#3a2028',6));return
    c.save();c.translate(x,y);c.scale(1,cl(op,0,1.18));e=P();e.addOval(S.Rect.MakeLTRB(-r,-r*1.12,r,r*1.12));c.drawPath(e,F('#fffdf8'));c.clipPath(e,True)
    ix,iy=lx*r*.4,ly*r*.4;c.drawCircle(ix,iy,r*.66,F(iris));c.drawCircle(ix,iy+r*.16,r*.46,F('#a8713c',.55));c.drawCircle(ix,iy,r*.34,F('#140c12'));c.drawCircle(ix+r*.24,iy-r*.28,r*.19,F('#ffffff'));c.drawCircle(ix-r*.22,iy+r*.28,r*.09,F('#ffffff',.8))
    el(c,0,-r*1.25,r*1.2,r*.5,F('#8a5a58',.35));c.restore()
    c.drawPath(pt(f'M {x-r*1.04} {y-r*.35*op} Q {x} {y-r*1.5*op} {x+r*1.04} {y-r*.35*op}'),K('#2c1820',5.5 if lash else 4))
def boca(c,x,y,b,s=1,tk=0):
    if b=='h':o=4+13*abs(math.sin(tk*11)*math.sin(tk*4.3+1));el(c,x,y,17*s,o,F('#6e2430'));el(c,x,y+o*.5,9*s,o*.35,F('#d86a6a'));return
    d={'n':f'M {x-15*s} {y} Q {x} {y+3} {x+15*s} {y}','s':f'M {x-24*s} {y-5} Q {x} {y+20} {x+24*s} {y-5}','t':f'M {x-18*s} {y+8} Q {x} {y-9} {x+18*s} {y+8}','g':None,'o':None,'S':None}[b]
    if d:c.drawPath(pt(d),K('#8c3b3b',6));return
    if b=='o':el(c,x,y+3,12*s,16*s,F('#6e2430'))
    elif b=='S':q=pt(f'M {x-28*s} {y-8} Q {x} {y+2} {x+28*s} {y-8} Q {x+18*s} {y+26} {x} {y+26} Q {x-18*s} {y+26} {x-28*s} {y-8} Z');c.drawPath(q,F('#6e2430'));c.save();c.clipPath(q,True);c.drawRect(S.Rect.MakeXYWH(x-30,y-10,60,12),F('#ffffff'));el(c,x,y+26,15,10,F('#e07a76'));c.restore()
    else:rr(c,x-20*s,y-7,40*s,15,6,F('#ffffff'));c.drawRoundRect(S.Rect.MakeXYWH(x-20*s,y-7,40*s,15),6,6,K('#8c3b3b',4))
def cabeza(c,k,t,lx=0,ly=0,op=1,brow=0,bo='n',lag=0,back=False,wind=0,tk=None):
    q=KD[k];sw=math.sin(t*2.1+1)*3+wind*(14+8*math.sin(t*9));bl=(t*1.0+lag*3.1)%3.7
    if bl<.13:op=min(op,.05)
    if k in('nora','nora43'):
        if k=='nora':c.drawPath(pt(f'M -112 -30 C -130 60 {-124+sw} 96 {-96+sw} 124 C -50 100 50 100 {96+sw} 124 C {124+sw} 96 130 60 112 -30 Z'),F(q['hr']))
        else:
            c.drawPath(pt(f'M -108 -30 C -120 60 -112 84 -84 104 L 84 104 C 112 84 120 60 108 -30 Z'),F(q['hr']));c.drawCircle(18+sw*.4,-136,44,F(q['hr']));c.drawPath(pt('M -10 -150 Q 20 -172 48 -146'),K(q['hh'],5))
    if back:
        if k=='nora43':el(c,0,-6,108,110,F(q['hr']));c.drawPath(pt('M -60 -70 Q 0 -110 60 -70'),K('#b9a9a8',7,.7));return
        if k=='nora':
            c.drawPath(pt(f'M 0 -122 C 80 -122 116 -60 114 0 C 116 60 {120+sw} 100 {92+sw} 122 C 40 134 -40 134 {-92+sw} 122 C {-120+sw} 100 -116 60 -114 0 C -116 -60 -80 -122 0 -122 Z'),LG(-110,0,110,0,[q['hr'],q['hh'],q['hr']]))
            for a in(-60,-20,24,64):c.drawPath(pt(f'M {a*.4} -110 Q {a} 0 {a+sw} 112'),K('#241620',4,.5))
            return
        el(c,0,0,100,108,LG(-100,0,100,0,['#aeb2c0','#d9dbe2','#a2a6b6']) if k=='abuelo' else F(q['hr']))
        if k=='abuelo':
            for a in range(-80,81,20):c.drawPath(pt(f'M {a*.9} -20 Q {a*1.1} 50 {a*.75} {100-abs(a)*.5}'),K('#8d92a4',4,.6))
            for a in(-98,98):el(c,a,14,13,22,F(q['sh']))
        if k=='abuelo':gorra(c,0,True)
        return
    f=lx*17;g=ly*9
    for sx in(-1,1):el(c,sx*98-lx*9,14,17,24,F(q['sk']));el(c,sx*98-lx*9,14,9,14,F(q['sh'],.6))
    fc=pt('M -96 -20 C -100 60 -60 112 0 114 C 60 112 100 60 96 -20 C 96 -100 -96 -100 -96 -20 Z');c.drawPath(fc,F(q['sk']));c.save();c.clipPath(fc,True)
    c.drawPath(pt('M 40 -120 C 90 -20 80 70 10 124 L 140 130 L 130 -120 Z'),F(q['sh'],.34));el(c,f-56,46,21,14,F('#ea7f6c',.42,6));el(c,f+58,46,21,14,F('#ea7f6c',.42,6))
    if k=='martin':c.drawPath(pt(f'M -100 20 C -80 50 -40 {34} {f} 40 C 40 34 80 50 100 20 L 100 130 L -100 130 Z'),F('#3a2830',.5,7))
    c.restore()
    r=23*q['eye'];ey=8+g
    for sx in(-1,1):
        x=sx*42+f;ojo(c,x,ey,r,lx,ly,op,q['iris'],q['sk'],q['sh'],k in('nora','nora43'))
        by=ey-r*1.5-13-(op-1)*10;d=brow*11;c.drawPath(pt(f'M {x-sx*21} {by+d} Q {x} {by-7} {x+sx*23} {by+4-d*.6}'),K('#4a2f34' if k!='abuelo' else '#f4f1ec',8 if k!='abuelo' else 13))
    c.drawPath(pt(f'M {f*1.5-5} {36+g} Q {f*1.5+9} {42+g} {f*1.5+2} {27+g}' if k!='abuelo' else f'M {f*1.5-12} {38+g} Q {f*1.5} {54+g} {f*1.5+14} {38+g}'),K(q['sh'],6))
    if k in('nora',):
        for a,b in((-52,36),(-40,42),(-62,43),(50,37),(62,42),(41,43)):c.drawCircle(a+f,b+g,2.3,F('#b97a5c',.7))
    if k=='abuelo':
        c.drawPath(pt(f'M -100 10 C -92 56 -64 52 {f-34} 56 C {f-20} 46 {f+20} 46 {f+34} 56 C 64 52 92 56 100 10 C 116 100 70 {186+sw*.5} {f*.5} {196+sw*.5} C -70 {186+sw*.5} -116 100 -100 10 Z'),LG(0,40,0,190,['#fbfaf6','#c9cbd6']))
        for a in(-44,-16,14,42):c.drawPath(pt(f'M {a} 92 Q {a*1.05} 130 {a*.6+sw*.4} 170'),K('#b4b8c6',4,.7))
        boca(c,f,76+g,bo,.8,t if tk is None else tk);c.drawPath(pt(f'M {f} 56 C {f-20} 46 {f-56} 56 {f-64} 78 C {f-40} 74 {f-16} 74 {f} 64 C {f+16} 74 {f+40} 74 {f+64} 78 C {f+56} 56 {f+20} 46 {f} 56 Z'),F('#ffffff'))
        gorra(c,lx);return
    boca(c,f,(74 if k!='martin' else 76)+g,bo,1,t if tk is None else tk)
    if k in('nora','nora43'):
        hr=pt(f'M -108 26 C -124 -70 -72 -128 4 -126 C 80 -126 124 -70 108 26 C 104 -10 94 -34 74 -52 C 60 -34 30 -28 {8+f*.3} -58 C -14 -26 -56 -22 -78 -44 C -94 -24 -104 -4 -108 26 Z')
        c.drawPath(hr,F(q['hr']));c.drawPath(pt('M -70 -78 Q -20 -112 40 -100'),K(q['hh'],9,.9));c.drawPath(pt('M -84 -56 Q -62 -84 -40 -92'),K(q['hh'],5,.7))
        if k=='nora':rr(c,58+f*.3,-62,34,11,5,F('#f0b429'))
        else:c.drawPath(pt('M 6 -122 C 40 -110 70 -84 78 -54'),K('#b9a9a8',9,.85))
        c.drawPath(pt(f'M -10 -122 Q {4+sw} -150 {22+sw} -138'),K(q['hr'],6))
    else:
        c.drawPath(pt('M -104 10 C -116 -80 -60 -132 10 -124 C 84 -124 116 -70 104 10 C 96 -20 88 -44 70 -60 C 30 -44 -20 -52 -40 -70 C -60 -48 -92 -30 -104 10 Z'),F(q['hr']));c.drawPath(pt('M -56 -92 Q 0 -118 50 -98'),K(q['hh'],8))
def gorra(c,lx,back=False):
    c.drawPath(pt('M -106 -34 C -122 -120 -60 -146 0 -146 C 60 -146 122 -120 106 -34 C 60 -58 -60 -58 -106 -34 Z'),LG(-110,0,110,0,['#2b3b5e','#1b2540']));c.drawPath(pt('M -108 -34 C -60 -62 60 -62 108 -34 L 106 -18 C 60 -44 -60 -44 -106 -18 Z'),F('#141b30'))
    if not back:c.drawPath(pt(f'M {-74+lx*20} -34 C -40 -20 40 -20 {74+lx*20} -34 C 60 -4 -60 -4 {-74+lx*20} -34 Z'),F('#0f1526'));c.drawCircle(lx*24,-70,14,F('#e2b04a'));c.drawCircle(lx*24,-70,6,F('#8a6420'))
def mano(c,x,y,rot,sk,sh,grip=0,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if not grip:
        for a,l in((-22,46),(-7,54),(8,52),(22,42)):
            r=math.radians(a);c.drawLine(math.sin(r)*14,-math.cos(r)*10,math.sin(r)*l,-math.cos(r)*l,K(sk,13))
        c.drawLine(18,4,36,-16,K(sk,14))
    el(c,0,0,25,27,F(sk));
    if grip:
        for i in range(4):el(c,-17+i*11,-12,8,13,F(sk));c.drawLine(-12+i*11,-20,-12+i*11,-6,K(sh,2.5,.6))
    c.restore()
def brazo(c,q,sx,el_,ha,grip,hold,w=50,rot=0):
    s0=(sx*88,176);a=P();a.moveTo(*s0);a.quadTo(el_[0],el_[1],ha[0],ha[1]);c.drawPath(a,K(q['cd'],w+5));c.drawPath(a,K(q['cl'],w-3))
    dx,dy=ha[0]-el_[0],ha[1]-el_[1];n=math.hypot(dx,dy) or 1;ang=math.degrees(math.atan2(dx,-dy))+rot;hx,hy=ha[0]+dx/n*22,ha[1]+dy/n*22
    if hold:hold(c,hx,hy)
    mano(c,hx,hy,ang,q['sk'],q['sh'],grip)
_off={}
def persona(c,x,y,s,k,t,m='noche',lx=0,ly=0,op=1,brow=0,bo='n',la=None,ra=None,lg=1,rg=1,hold=None,holdl=None,back=False,tint=None,rim=None,rs=1,lag=0,wind=0,flip=1,tilt=0,legs=True,tk=None,lit=0,scarf=False,shake=0):
    q=KD[k];T=tint or PAL[m]['tint'];b=1+.012*math.sin(t*1.9+lag);r=C(rim or PAL[m]['rim'])
    T=[lp(a,1.0,lit) for a in T];x+=shake*math.sin(t*41)*3
    cf=S.ColorFilters.Matrix([T[0],0,0,0,0,0,T[1],0,0,0,0,0,T[2],0,0,0,0,0,1,0])
    c0=c;M=c.getTotalMatrix();bb=M.mapRect(S.Rect.MakeLTRB(x-430*s,y-440*s,x+430*s,y+(880 if legs else 1200)*s))
    dv=c0.getBaseLayerSize();ir=S.IRect.MakeLTRB(max(0,int(bb.left())),max(0,int(bb.top())),min(dv.width(),int(bb.right())+1),min(dv.height(),int(bb.bottom())+1))
    if ir.width()<=0 or ir.height()<=0:return
    if 'o' not in _off:_off['o']=S.Surface(W,H)
    c=_off['o'].getCanvas();n0=c.save();c.clipRect(S.Rect.Make(ir));c.clear(0);c.setMatrix(M);c.translate(x,y);c.scale(s*flip,s);c.rotate(tilt)
    kid=k=='nora'
    if legs:
        L=690 if kid else 820
        for sx in(-1,1):
            c.drawPath(poly([(sx*8,470),(sx*82,470),(sx*66,L),(sx*18,L)]),LG(-80,0,80,0,[q['pant'],mix(q['pant'],'#0a1020',.4)]));rr(c,sx*42-44+sx*6,L-14,88,46,18,F('#3a2a2c' if k!='martin' else '#2f6a4a'))
    B=lambda sx,p,g,h:brazo(c,q,sx,p[0],p[1],g,h)
    la=la or((-134,290),(-112,420));ra=ra or((134,290),(112,420))
    if back:B(-1,la,lg,holdl);B(1,ra,rg,hold)
    w=88 if kid else 104
    bd=pt(f'M -34 128 C -70 132 {-w} 142 {-w-6} 190 C {-w-2} 300 {-w+2} 400 {-w-4} 496 C -40 512 40 512 {w+4} 496 C {w-2} 400 {w+2} 300 {w+6} 190 C {w} 142 70 132 34 128 Z')
    rr(c,-28,86,56,70,18,F(q['sh']))
    if k=='martin':c.drawPath(pt('M -112 70 C -130 160 -60 190 0 190 C 60 190 130 160 112 70 C 60 120 -60 120 -112 70 Z'),F(q['cd']))
    c.drawPath(bd,LG(-w,0,w,0,[q['cl'],q['cl'],q['cd']],[0,.45,1]));c.save();c.clipPath(bd,True)
    if k in('nora','nora43','abuelo'):
        for i in range(-5,6):c.drawLine(i*20,140,i*21,520,K(q['cd'],3,.35))
        c.drawRect(S.Rect.MakeLTRB(-130,474,130,520),F(q['cd'],.8))
        if kid:
            for i in range(-6,7):el(c,i*19,236+(i%2)*8,7,7,F('#ffd9a0',.9))
            c.drawLine(-120,218,120,218,K('#ffd9a0',4,.8));c.drawLine(-120,262,120,262,K('#ffd9a0',4,.8))
    if k=='martin' and not back:c.drawLine(0,150,0,520,K(q['cd'],6));[rr(c,-9,200+i*78,18,30,5,F('#7a5412')) for i in range(4)]
    c.restore()
    if k=='abuelo':rr(c,-46,104,92,50,20,F(q['cl']));c.drawPath(pt('M -46 130 Q 0 146 46 130'),K(q['cd'],4))
    elif k!='martin':c.drawPath(pt('M -44 134 Q 0 166 44 134 Q 0 188 -44 134 Z'),F(q['cd']))
    if scarf:c.drawPath(pt(f'M -60 116 Q 0 160 60 116 L 66 150 Q 0 196 -66 150 Z'),F('#f0b429'));c.drawPath(pt(f'M 30 150 Q {60+wind*30} 220 {50+wind*70+8*math.sin(t*4)} 300 L {90+wind*70+8*math.sin(t*4)} 296 Q 100 220 66 146 Z'),F('#d99a1c'))
    c.save();c.translate(0,-4+3*math.sin(t*1.9+lag));c.rotate(lx*3);cabeza(c,k,t,lx,ly,op*(1/b if 0 else 1),brow,bo,lag,back,wind,tk);c.restore()
    if not back:B(-1,la,lg,holdl);B(1,ra,rg,hold)
    c.restoreToCount(n0);im=_off['o'].makeImageSnapshot(ir);z=M.getScaleX()*max(s,.4)
    c0.save();c0.resetMatrix();rp=S.Paint(ColorFilter=S.ColorFilters.Blend(S.Color4f(r.fR,r.fG,r.fB,.6).toColor(),S.BlendMode.kSrcIn))
    c0.drawImage(im,ir.left()+rs*5*z,ir.top()-3*z,S.SamplingOptions(S.FilterMode.kLinear),rp);c0.drawImage(im,ir.left(),ir.top(),S.SamplingOptions(),S.Paint(ColorFilter=cf));c0.restore()
# ---------- objetos
def linterna(on=0,rot=0,s=1,mv=False):
    def f(c,x,y):
        c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
        if on>0:c.drawPath(poly([(0,-70),(-90,-420),(90,-420)]),LG(0,-70,0,-420,[('#fff0b8',.6*on),('#fff0b8',0)],None,True));glow(c,0,-78,170,'#ffe6a0',.95*on)
        rr(c,-16,-40,32,120,8,LG(-16,0,16,0,['#8a929e','#4a505c']));c.drawPath(poly([(-16,-38),(-32,-78),(32,-78),(16,-38)]),LG(-32,0,32,0,['#a8b0bc','#5a606c']));el(c,0,-78,32,9,F('#fff6d0' if on>.1 else '#c8d4dc'));rr(c,-6,-16,12,22,5,F('#c8433f'))
        c.restore()
    return f
def taza(c,x,y,s=1,cic=0,vap=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.drawPath(pt('M 52 -60 C 104 -70 104 10 46 0'),K('#1f5fae',17));b=pt('M -58 -88 L 58 -88 C 58 -20 50 30 36 38 L -36 38 C -50 30 -58 -20 -58 -88 Z')
    c.drawPath(b,LG(-58,0,58,0,['#5fa8ee','#2f7ed0','#1a4f96'],[0,.4,1]));el(c,0,-88,58,13,F('#123a70'));
    if vap:el(c,0,-86,50,9,F('#5a3420'))
    c.drawPath(pt('M -36 -60 Q -40 -20 -30 14'),K('#ffffff',7,.45));c.drawPath(pt('M -20 -30 Q -10 -44 0 -30 Q 10 -16 20 -30'),K('#d8ecff',5,.9));c.drawPath(pt('M -20 -10 Q -10 -24 0 -10 Q 10 4 20 -10'),K('#d8ecff',5,.9))
    if cic:
        for q in('M -58 -50 L -22 -36 L -30 6 L -8 38','M -22 -36 L 8 -56 L 0 -80','M 8 -56 L 40 -34 L 56 -46','M 40 -34 L 26 4 L 34 36','M -30 6 L 26 4'):c.drawPath(pt(q),K('#f4d9a0',4))
    if vap:
        for i in(-22,2,26):
            a=math.sin(t*1.6+i)*12;c.drawPath(pt(f'M {i} -104 C {i+a} -140 {i-a} -170 {i+a*.6} -214'),K('#ffffff',9,.24,5))
    c.restore()
SHD=[[(-58,-88),(-10,-88),(-22,-36),(-58,-50)],[(-10,-88),(58,-88),(56,-46),(40,-34),(8,-56)],[(-58,-50),(-22,-36),(-30,6),(-46,20)],[(-22,-36),(8,-56),(40,-34),(26,4),(-30,6)],[(-30,6),(26,4),(34,36),(-8,38)],[(40,-34),(56,-46),(46,18),(34,36),(26,4)],[(52,-60),(84,-50),(82,-10),(46,0)]]
def anicos(c,x,y,s,u,seed=1):
    r=random.Random(seed)
    for i,p in enumerate(SHD):
        cx=sum(a for a,_ in p)/len(p);cy=sum(b for _,b in p)/len(p);vx=(r.random()-.5)*620+cx*3;vy=-260-r.random()*320;w=(r.random()-.5)*900;px=cx+vx*min(u,.62);py=min(cy+vy*u+900*u*u,30+r.random()*46);k=u if cy+vy*u+900*u*u<30 else min(u,.75)
        c.save();c.translate(x+px*s,y+py*s);c.rotate(w*k);c.scale(s,s);c.drawPath(poly([(a-cx,b-cy) for a,b in p]),LG(-40,-40,40,40,['#5fa8ee','#1a4f96']));c.drawPath(poly([(a-cx,b-cy) for a,b in p]),K('#cfe6ff',3,.8));c.restore()
def reloj(c,x,y,s,t,corre=True):
    c.save();c.translate(x,y);c.scale(s,s)
    c.drawPath(pt('M -70 -430 L 70 -430 L 96 -170 L -96 -170 Z'),LG(-90,0,90,0,['#7a4a30','#4a2a1c']));c.drawPath(pt('M -70 430 L 70 430 L 96 170 L -96 170 Z'),LG(-90,0,90,0,['#7a4a30','#4a2a1c']))
    for i in(-1,1):c.drawLine(i*64,-420,i*86,-190,K('#c49a6c',4,.7));c.drawLine(i*64,420,i*86,190,K('#c49a6c',4,.7))
    rr(c,200,-26,46,52,10,F('#c8a050'));[c.drawLine(204,-18+i*12,242,-18+i*12,K('#7a5a20',3)) for i in range(4)]
    c.drawCircle(0,0,212,LG(-150,-200,150,200,['#f4dc98','#a87c30','#6a4a18']));c.drawCircle(0,0,184,F('#f7f0de'));c.drawCircle(0,0,184,K('#8a6424',5))
    for i in range(60):
        a=i*math.pi/30;r=150 if i%5==0 else 166;c.drawLine(math.sin(a)*r,-math.cos(a)*r,math.sin(a)*174,-math.cos(a)*174,K('#3a2a24',8 if i%5==0 else 3))
    tk=math.floor(t*2)/2+min(1,(t*2%1)*7)*.5 if corre else 0
    for a,l,w,co in((tk*.0085+4.0,92,14,'#2a2024'),(tk*.1+1.1,136,9,'#2a2024'),(tk*6*math.pi/180*1.0,150,4,'#c8433f')):c.drawLine(-math.sin(a)*20,math.cos(a)*20,math.sin(a)*l,-math.cos(a)*l,K(co,w))
    c.drawCircle(0,0,12,F('#c8433f'));c.drawPath(pt('M -120 -110 Q -40 -176 60 -150 Q -30 -130 -90 -60 Z'),F('#ffffff',.35));c.restore()
def papel(c,x,y,w,h,rot,lines,rev=9,sz=80,rayas=True,col='#f3e7c9',ink='#2a2a4a',folds=False):
    c.save();c.translate(x,y);c.rotate(rot);c.drawRect(S.Rect.MakeXYWH(-w/2+14,-h/2+20,w,h),F('#000010',.5,22));c.drawRect(S.Rect.MakeXYWH(-w/2,-h/2,w,h),LG(-w/2,-h/2,w/2,h/2,[col,mix(col,'#8a7050',.25)]))
    if rayas:
        for i in range(int(h/62)):c.drawLine(-w/2,-h/2+70+i*62,w/2,-h/2+70+i*62,K('#7f9cc0',2,.4))
        c.drawLine(-w/2+90,-h/2,-w/2+90,h/2,K('#d06060',2.5,.5))
    if folds:
        for i in(-1,0,1):c.drawLine(i*w/4,-h/2,i*w/4,h/2,K('#8a7050',5,.4,1.5))
        c.drawLine(-w/2,0,w/2,0,K('#8a7050',6,.45,1.5))
    for L in lines:
        s,xx,yy=L[:3];r=L[3] if len(L)>3 else 1;ic=L[4] if len(L)>4 else ink;z=L[5] if len(L)>5 else sz
        if r>0:tx(c,s[:max(0,math.ceil(len(s)*cl(r)))],xx,yy,z,F(ic),'hand',L[6] if len(L)>6 else 0)
    c.restore()
# ---------- interiores
def cupula(c,t,m,on=1,norte=0,sur=0,ray=0,bt=None,puerta=1,nx=1180,lens=True,sinlente=False,fogk=1):
    "sala de la lampara: ventanal, lente a la izquierda, puerta a la derecha"
    mar(c,t,m,None,norte=norte,sur=sur,ray=ray,bt=bt,hz=560,nx=nx,ns=1.15,fogk=fogk)
    d=.42 if on<.5 else .62;am=on
    k=lambda h,e=1:mix((0.02,.03,.08),h,d*e)
    fr=F(k('#5a6a80'));
    for x in(560,1010,1460):c.drawRect(S.Rect.MakeLTRB(x-13,-50,x+13,860),LG(x-13,0,x+13,0,[k('#8a9cb4'),k('#3a4658')]))
    c.drawRect(S.Rect.MakeLTRB(-50,-50,W+50,64),F(k('#33405a')));c.drawRect(S.Rect.MakeLTRB(-50,330,W+50,346),fr)
    c.drawRect(S.Rect.MakeLTRB(-50,800,W+50,1200),LG(0,800,0,1100,[k('#5b4a48'),k('#241c2a')]));c.drawRect(S.Rect.MakeLTRB(-50,790,W+50,822),F(k('#8a9cb4')))
    for i in range(-8,18):c.drawLine(960+(i-5)*150,822,960+(i-5)*330,1140,K(k('#2c2028'),4,.8))
    if puerta:
        c.drawRect(S.Rect.MakeLTRB(1610,-50,W+60,860),LG(1610,0,W,0,[k('#4a5870'),k('#28324a')]));rr(c,1668,190,220,660,10,LG(1668,0,1888,0,[k('#7a5238'),k('#4c3020')]))
        for i in(1,2,3):c.drawLine(1668+i*55,196,1668+i*55,846,K(k('#33201a'),4))
        rr(c,1680,270,196,24,4,F(k('#3a4658')));rr(c,1680,720,196,24,4,F(k('#3a4658')));c.drawCircle(1700,530,13,F(k('#e2b04a',1.4)));rr(c,1650,440,110,26,8,F(k('#9aa4b4')))
    if lens:lente(c,300,520,1,on,t)
    if am>0:c.drawPaint(RG(300,480,1500,[('#ffcf7a',.34*am),('#ffb050',.10*am),('#ffb050',0)],[0,.45,1]))
def lente(c,x,y,s,on,t,manual=0):
    c.save();c.translate(x,y);c.scale(s,s);d=.5+.5*on
    k=lambda h:mix((.02,.04,.1),h,d);rr(c,-70,300,140,240,8,LG(-70,0,70,0,[k('#c89a4a'),k('#5e401c')]));rr(c,-150,268,300,44,10,LG(-150,0,150,0,[k('#e6bc66'),k('#7a5426')]));rr(c,-120,-330,240,34,10,F(k('#c89a4a')))
    o=max(on,manual)
    b=pt('M -110 -300 C -200 -160 -200 130 -120 270 L 120 270 C 200 130 200 -160 110 -300 Z');c.drawPath(b,LG(-180,0,180,0,[('#7fb8c8',.40),('#d8ecec',.42+.1*o),('#5f98b0',.40)]))
    c.save();c.clipPath(b,True)
    if o>0:c.drawPaint(RG(0,-10,330,[('#fff2c0',.8*o),('#ffc860',.22*o),('#ffcf6a',0)],[0,.3,1]))
    for i in range(1,8):c.drawOval(S.Rect.MakeLTRB(-26*i,-10-34*i*1.15,26*i,-10+34*i*1.15),K('#eaffff',5,.55));c.drawOval(S.Rect.MakeLTRB(-26*i-4,-10-34*i*1.15,26*i-4,-10+34*i*1.15),K('#2c5a70',3,.4))
    c.drawCircle(0,-10,24,F('#ffffff',.35+.6*o));c.restore();c.drawPath(b,K(k('#e6bc66'),12));c.restore()
    if o>0:glow(c,x,y-10*s,640*s,'#ffc870',.30*o)
def cocina(c,t,m='noche',cup=1,foto=True,luz=1,mesa=True):
    d=.95;w=lambda h:mix((.05,.04,.09),h,d)
    c.drawRect(S.Rect.MakeLTRB(-60,-60,W+60,820),LG(0,0,W,0,['#4a5f62','#5d7470','#3a4c56']))
    for i in range(0,W,96):c.drawLine(i,-20,i,820,K('#2e4048',3,.5))
    c.drawRect(S.Rect.MakeLTRB(-60,810,W+60,1200),LG(0,810,0,1080,['#6e4c3a','#38252a']));c.drawRect(S.Rect.MakeLTRB(-60,796,W+60,818),F('#8a6448'))
    # ventana
    c.save();c.clipRect(S.Rect.MakeLTRB(1280,170,1660,560));c.save();c.translate(1190,60);c.scale(.36,.72);cielo(c,t,m);agua(c,t,m,n=5);c.restore();c.restore()
    c.drawRect(S.Rect.MakeLTRB(1280,170,1660,560),K('#8a6448',26));c.drawLine(1470,170,1470,560,K('#8a6448',14));c.drawLine(1280,365,1660,365,K('#8a6448',14));rr(c,1240,566,460,28,6,F('#a87a56'))
    for sx,x in((1,1262),(-1,1678)):c.drawPath(poly([(x-sx*30,140),(x+sx*70,140),(x+sx*28,360),(x-sx*30,590)]),F('#c8564a'))
    # alacena
    rr(c,180,190,520,30,5,F('#9a6e4c'));rr(c,180,420,520,30,5,F('#9a6e4c'));c.drawRect(S.Rect.MakeLTRB(188,216,692,424),F('#1e2a34',.45))
    for i,(x,co) in enumerate(((240,'#d9b38a'),(330,'#c98a68'),(610,'#a8b88a'))):rr(c,x-36,330,72,90,10,LG(x-36,0,x+36,0,[co,mix(co,'#201820',.4)]));rr(c,x-40,320,80,16,6,F('#6b4a38'))
    if cup:taza(c,470,382,.95);glow(c,470,350,150,'#6ab0ff',.25)
    for i in range(4):c.drawLine(240+i*110,450,240+i*110,480,K('#3a2a24',5));el(c,240+i*110,510,34-i*3,34-i*3,F(['#b0643c','#8a929e','#c89a4a','#6b7480'][i]))
    if foto:foto_(c,960,330,.62)
    if mesa:
        rr(c,420,800,1080,44,10,LG(0,800,0,844,['#b88658','#7a5236']));c.drawRect(S.Rect.MakeLTRB(480,844,530,1200),F('#5e3e2c'));c.drawRect(S.Rect.MakeLTRB(1390,844,1440,1200),F('#5e3e2c'))
    c.drawLine(960,-60,960,80,K('#1c1a24',6));c.drawPath(poly([(900,140),(935,76),(985,76),(1020,140)]),F('#c8433f'));el(c,960,142,40,14,F('#fff0c0',luz));glow(c,960,150,900,'#ffb85a',.42*luz);glow(c,960,150,260,'#ffe0a0',.6*luz)
def foto_(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-190,-230,380,460,8,F('#6b4530'));c.drawRect(S.Rect.MakeLTRB(-160,-200,160,200),LG(0,-200,0,200,['#8fc6d8','#e8d8b0']));c.save();c.clipRect(S.Rect.MakeLTRB(-160,-200,160,200));c.drawRect(S.Rect.MakeLTRB(-160,60,160,200),F('#3f86a8'))
    persona(c,-40,-40,.62,'martin',1,'dia',bo='S',legs=False,lx=.4);persona(c,78,50,.44,'nora',1,'dia',bo='S',legs=False,lx=-.4);c.restore();c.drawPath(poly([(-160,-200),(-40,-200),(-160,40)]),F('#ffffff',.16));c.restore()
def playa(c,t,m='alba',sur=0,b=0):
    mar(c,t,m,None,sur=sur,hz=470,amp=.7)
    if b>0:bote(c,lp(1250,960,b),lp(690,835,b)+6*math.sin(t*1.4),lp(.5,1.05,b),m,.05*math.sin(t*1.2)-.03)
    y=820+18*math.sin(t*.9);c.drawPath(pt(f'M -100 {y+40} C 300 {y-50} 700 {y+90} 1100 {y+20} C 1500 {y-30} 1700 {y+50} 2050 {y} L 2050 1200 L -100 1200 Z'),F('#fff4e4',.75));c.drawPath(pt('M -100 900 C 300 830 700 960 1100 890 C 1500 850 1700 920 2050 870 L 2050 1200 L -100 1200 Z'),LG(0,850,0,1080,['#caa283','#7a5c60']))
    for x,yy,r in((90,900,150),(280,960,100),(1800,900,170),(1640,980,90)):c.drawPath(poly([(x-r,yy+r*.7),(x-r*.6,yy-r*.3),(x,yy-r*.6),(x+r*.7,yy-r*.2),(x+r,yy+r*.7)]),LG(x-r,yy-r,x+r,yy+r,['#6f7488','#2c3048']))
def muelle(c,t,m='alba',sur=0,bx=1330):
    mar(c,t,m,None,sur=sur,hz=470,amp=.7);barco(c,bx,790+8*math.sin(t*1.2),1.25,t,m,.02*math.sin(t),.4)
    c.drawPath(poly([(-100,850),(1150,850),(1300,1200),(-100,1200)]),LG(0,850,0,1080,['#a87c62','#4a3444']))
    for i in range(6):yy=850+i*i*9+i*18;c.drawLine(-100,yy,1150+(yy-850)*.42,yy,K('#3a2834',4+i,.7))
    for x in(180,620,1060):rr(c,x,740,44,190,8,LG(x,0,x+44,0,['#8a6450','#4a3038']));el(c,x+22,742,22,8,F('#b08a70'))
_bg={}
def fondo(c,key,fn,t,blur=7,par=14,dim=0):
    if key not in _bg:
        s=S.Surface(480,270);k=s.getCanvas();k.scale(.25,.25);fn(k);im=s.makeImageSnapshot();s2=S.Surface(480,270);s2.getCanvas().drawImage(im,0,0,S.SamplingOptions(),S.Paint(ImageFilter=S.ImageFilters.Blur(blur,blur,S.TileMode.kClamp)))
        if len(_bg)>12:_bg.clear()
        s3=S.Surface(W+120,H+72);s3.getCanvas().drawImageRect(s2.makeImageSnapshot(),S.Rect.MakeWH(W+120,H+72),S.SamplingOptions(S.CubicResampler.Mitchell()));_bg[key]=s3.makeImageSnapshot()
    x=math.sin(t*.35)*par;c.drawImage(_bg[key],-60+x,-36,S.SamplingOptions(S.FilterMode.kLinear))
    if dim:c.drawPaint(F('#02040c',dim))
_ps=[]
def post(c,t,n,vig=1):
    if not _ps:
        for g in GR:
            q=S.Surface(W,H);k=q.getCanvas();k.clear(0);k.drawPaint(RG(960,500,1230,[('#000008',0),('#000008',.04),('#000008',.62)],[0,.55,1],add=False));k.drawImageRect(g,S.Rect.MakeXYWH(0,0,W,H),S.SamplingOptions());_ps.append(q.makeImageSnapshot())
    c.drawImage(_ps[n%5],0,0)
