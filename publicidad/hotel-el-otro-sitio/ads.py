# Tres propuestas de 7 s. Uso: python3 ads.py <piscina|karaoke|puerta> <carpeta voz> [segundo -> still.png]
import sys,os,json,subprocess
D=os.path.dirname(os.path.abspath(__file__));EP=os.path.join(D,'../../episodes/el-plato-de-mas')
os.chdir(EP);sys.path[:0]=[EP,os.path.join(D,'../../engine')]
from scenes import *
os.chdir(D);R=json.load(open('tiempos.json'));DUR=7.0
G1,G2='#e9c98a','#a87a3c';INK='#0d0a10';RED='#ff5a4d'
def lin(a,b,t):return ss((t-a)/(b-a))
def fill(c,col):c.set_source_rgba(*(hx(col) if isinstance(col,str) else col));c.paint()
def glow(c,x,y,r,col,a):rad(c,x,y,r,[(0,hx(col,a)),(1,hx(col,0))]);c.paint()
def lit(c,base,lights=(),vig=.5,n=None):
    """multiplica lo ya dibujado por un mapa de luz"""
    s=c.get_target();a=arr(s);a[:,:,:3]=cv2.multiply(a[:,:,:3],mp(n,base,lights,vig=vig),scale=1/255);s.mark_dirty()
def mic(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-13,0,26,120,12,'#26222c');ell(c,0,-8,30,34,'#c9ced8')
    for i in(-1,0,1):line(c,[(-24,-8+i*13),(24,-8+i*13)],3,'#8d94a3')
    rr(c,-22,20,44,12,5,'#e9c98a');c.restore()
def note(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,20,15,col,-.35);line(c,[(17,-4),(17,-76)],7,col);line(c,[(17,-76),(44,-56)],11,col);c.restore()
def palm(c,x,y,s,t,q=0):
    c.save();c.translate(x,y);c.scale(s,s);line(c,[(0,0),(30,-220),(10,-470)],34,'#8a5a3a')
    for i in range(7):
        a=-math.pi+i*math.pi/6+.05*math.sin(t*1.6+i+q);ex,ey=10+270*math.cos(a),-470+150*math.sin(a)+90
        c.move_to(10,-470);c.curve_to(10+130*math.cos(a),-560+90*math.sin(a),ex,ey-90,ex,ey);c.curve_to(ex-40*math.cos(a),ey-60,10+90*math.cos(a),-480+60*math.sin(a),10,-470);c.close_path();c.set_source_rgba(*hx('#3f9a5c' if i%2 else'#2f8350'));c.fill()
    c.restore()
# ---------- lugares ----------
def patio():
    s,c=new();grad(c,0,0,0,900,[(0,'#4fb6ea'),(1,'#d4f0f7')]);c.paint()
    glow(c,860,240,420,'#fff3b8',.95);ell(c,860,240,80,80,'#fff6cf')
    for x,y,k in((180,300,1),(560,200,.7)):
        for a,b,r in((0,0,60),(70,-18,76),(150,4,56)):ell(c,x+a*k,y+b*k,r*1.3*k,r*.7*k,hx('#ffffff',.9))
    # edificio de dos pisos, inventado (no copia la fachada real)
    c.rectangle(0,520,W,440);c.set_source_rgba(*hx('#e9b98b'));c.fill();rr(c,-20,496,W+40,40,6,'#b9683f');c.rectangle(0,728,W,20);c.set_source_rgba(*hx('#c98d60'));c.fill()
    for i in range(5):
        x=50+i*215;rr(c,x,570,120,130,10,'#fff0d8');rr(c,x+10,580,100,110,6,'#5f98b4');line(c,[(x+60,580),(x+60,690)],7,'#fff0d8')
        rr(c,x-6,780,132,170,50,'#fff0d8');rr(c,x+8,794,104,156,42,'#8f5332')
    c.rectangle(0,940,W,1000);c.set_source_rgba(*hx('#74b862'));c.fill()
    for i in range(22):ell(c,i*52,945,46,34,'#4f9a50')
    return blur(s,5)
def pool(c,t):
    P(c,bg('patio',patio),1.03);palm(c,70,1010,.95,t);palm(c,1010,1010,.8,t,2)
    ell(c,540,1500,800,440,'#f3dfc0');ell(c,540,1510,745,395,'#d9bb92');ell(c,540,1524,735,385,'#22a9dd')
    c.save();ell(c,540,1524,735,385,'#22a9dd');c.translate(540,1524);c.scale(735,385);c.arc(0,0,1,0,7);c.restore();c.save();c.clip()
    for j in range(11):
        for i in range(8):
            x=i*170-60+(j%2)*85+18*math.sin(t*1.5+j);y=1200+j*68;w=46+22*math.sin(t*2+i*2+j)
            line(c,[(x-w,y),(x,y-13),(x+w,y)],8,hx('#aeeaf8',.55))
    c.restore()
def ring(c,x,y,s,t,front):
    # flotador: mitad de atras y mitad de delante
    c.save();c.translate(x,y);c.scale(s,s*.42);c.set_line_width(86);a0,a1=(0,math.pi) if front else(math.pi,2*math.pi)
    for i in range(6):
        c.new_path();c.arc(0,0,190,a0+i*math.pi/6,a0+(i+1)*math.pi/6+.01);c.set_source_rgba(*hx(RED if i%2 else'#ffffff'));c.stroke()
    c.restore()
def splash_(c,x,y,t,n=12):
    for i in range(n):
        g=(t*1.3+i/n)%1;a=math.pi*(.15+.7*((i*.37)%1));ell(c,x+math.cos(a)*170*g,y-math.sin(a)*330*g+300*g*g,11*(1-g)+4,13*(1-g)+4,hx('#d9f6ff',.9*(1-g*.6)))
def pool_kids(c,t,y=0):
    b=math.sin(t*2.6)*12
    c.save();c.rectangle(0,0,W,1440+b+y);c.clip();leo(c,790,1115+b+y,1.3,la=[(-68,140),(-120,60),(-128,-40)],ra=[(68,140),(120,60),(128,-40)],op=blink(t,2.9),lx=-.4,mouth='smile',brow=0);c.restore()
    ell(c,790,1440+b+y,150,24,hx('#d9f6ff',.75));splash_(c,640,1440+y,t);splash_(c,950,1440+y,t+.5)
    b=math.sin(t*2.2+1)*12;w=math.sin(t*9)*22;ring(c,330,1520+b+y,1.12,t,0)
    c.save();c.rectangle(0,0,W,1530+b+y);c.clip();luna(c,330,1130+b+y,1.45,legs=0,ra=[(62,136),(124,60),(140+w,-50)],la=[(-62,136),(-116,180),(-130,230)],op=blink(t,2.4),lx=.3,mouth='smile',brow=0);c.restore();ring(c,330,1520+b+y,1.12,t,1)
def stage():
    s,c=new();grad(c,0,0,0,H,[(0,'#2a1150'),(.6,'#6a1f86'),(1,'#2b1038')]);c.paint()
    for i in range(12):rr(c,i*96,0,46,1330,0,hx('#8c2fa8',.35))
    c.rectangle(0,1330,W,600);c.set_source_rgba(*hx('#32143f'));c.fill()
    r=random.Random(3)
    for i in range(46):ell(c,r.random()*W,r.random()*1250,14+r.random()*26,14+r.random()*26,hx(('#ff5fb0','#ffb84a','#58d0ff')[i%3],.35))
    return blur(s,14)
def karaoke(c,t):
    P(c,bg('stage',stage),1.04)
    for i,(x,k) in enumerate(((120,'#ff4fa8'),(420,'#ffb84a'),(700,'#49c8ff'),(980,'#8dff7a'))):
        a=.32*math.sin(t*2.1+i*1.7);c.save();c.translate(x,-30);c.rotate(a);grad(c,0,0,0,1500,[(0,hx(k,.55)),(1,hx(k,0))]);c.move_to(-14,0);c.line_to(14,0);c.line_to(210,1500);c.line_to(-210,1500);c.close_path();c.fill();c.restore()
    line(c,[(800,0),(800,310)],5,'#cfd3e0');c.save();c.translate(800,400);ell(c,0,0,96,96,'#8f97b8');c.arc(0,0,96,0,7);c.clip()
    for i in range(-5,6):
        for j in range(-5,6):
            v=.5+.5*math.sin(i*2.3+j*1.9+t*7);rr(c,i*20-8.5,j*20-8.5,17,17,2,hx('#ffffff',.15+.75*v))
    c.restore()
    for i in range(7):
        g=(t*.45+i/7)%1;note(c,120+(i*331)%860+30*math.sin(t*3+i),1250-g*800,1.1,hx(('#ffd36b','#ff8fc8','#8fe4ff')[i%3],math.sin(g*math.pi)))
def feet(c,x,y,s):
    for q in(-1,1):line(c,[(x+q*42*s,y),(x+q*42*s,y+62*s)],46*s,'#35539b');rr(c,x+q*42*s-36*s,y+62*s,72*s,36*s,16*s,'#f4f1f4')
def singers(c,t,y=0):
    k=abs(math.sin(t*6.2))*18;m='o' if int(t*7)%2 else'smile'
    for q in(-1,1):ell(c,540+q*90,700-k+y+1070,80,36,'#4a2d3f')
    ma(c,540,700-k+y,1.9,op=blink(t,3) if int(t*2)%3 else .1,mouth=m,brow=-.2,ra=[(72,140),(150,190),(60,128)],la=[(-72,140),(-150,90),(-170,-20+k)]);mic(c,540+58*1.9,700-k+y+100*1.9,1.5,.35)
    k=abs(math.sin(t*6.2+.8))*20;w=math.sin(t*12)*16
    luna(c,215,1090-k+y,1.45,op=blink(t,2.4),lx=.5,ly=-.3,mouth='smile',brow=0,la=[(-62,136),(-116,60),(-110+w,-40)],ra=[(62,136),(120,60),(124+w,-40)])
    feet(c,875,1130-k+y+318*1.35,1.35);leo(c,875,1130-k+y,1.35,op=blink(t,2.8),lx=-.5,ly=-.3,mouth=m,brow=0,la=[(-68,140),(-124,60),(-124+w,-40)],ra=[(68,140),(124,60),(120+w,-40)])
def food(c,t):
    P(c,bg('r',room),1.2,0,-120);glow(c,540,700,800,'#ffcf7a',.4);leo(c,790,760,1.7,op=blink(t,3),ly=.8,lx=-.3,mouth='smile',brow=0);luna(c,290,730,1.75,legs=0,op=blink(t,2.5),ly=.8,lx=.3,mouth='smile',brow=0);table(c,1190)
    for x,y,s in((290,1330,1.15),(790,1330,1.15)):plate(c,x,y,s,1,t)
    ell(c,540,1545,330,86,'#ffffff');ell(c,540,1540,280,66,'#dfe6ee')
    r=random.Random(8)
    for i in range(34):a=r.random()*6.28;q=r.random()**.5;ell(c,540+q*230*math.cos(a),1515+q*48*math.sin(a),30,20,('#fff4dc','#f7e3b4','#ffd97a')[i%3],r.random()*3)
    for i in range(6):ell(c,390+i*60,1485+(i%2)*26,38,22,('#c2673a','#d9813f')[i%2],.4)
    for i in range(9):line(c,[(400+i*36,1470+(i%3)*20),(424+i*36,1462+(i%3)*20)],8,'#4f9a4c')
# ---------- marca ----------
def diamond(c,x,y,r,k=1,lw=5):
    for q,w in((1,lw),(.88,2.5),(.6,2.5)):
        p=[(x,y-r*q),(x+r*q*1.12,y),(x,y+r*q),(x-r*q*1.12,y)];line(c,p+[p[0]] if 0 else [p[0],p[1],p[2],p[3],p[0]],w,hx(G1 if q==1 else G2,k))
def sign(c,t0,t,y=560,big=1):
    """letrero negro y dorado; sustituir por el logo real cuando lo envien"""
    k=back((t-t0)/.35)
    if k<=0:return
    c.save();c.translate(540,y);c.scale(k*big,k*big)
    rr(c,-440,-270,880,560,26,hx('#000000',.35));rr(c,-430,-285,860,560,24,INK)
    for o,w in((22,5),(36,2.5)):rr(c,-430+o,-285+o,860-2*o,560-2*o,10);c.set_line_width(w);c.set_source_rgba(*hx(G2 if w<4 else G1));c.stroke()
    c.save();c.rectangle(-385,-240,770,470);c.clip();diamond(c,0,-20,212,.38);c.restore()
    text(c,'HOTEL',0,-120,54,G1);text(c,'EL OTRO SITIO',0,10,96,'#ffffff')
    line(c,[(-170,56),(-30,56)],3,G2);line(c,[(30,56),(170,56)],3,G2);poly(c,[(0,42),(14,56),(0,70),(-14,56)],G1)
    text(c,'Piscina · Restaurante · Karaoke',0,124,40,G1);text(c,'Sunampe, Chincha',0,190,46,'#ffffff')
    p=lin(t0+.45,t0+1.15,t)
    if 0<p<1:
        c.rectangle(-430,-285,860,560);c.clip();x=-700+1400*p;grad(c,x-90,0,x+90,40,[(0,hx('#ffffff',0)),(.5,hx('#ffffff',.3)),(1,hx('#ffffff',0))]);c.paint()
    c.restore()
def handle(c,t0,t,y=950):
    k=back((t-t0)/.3)
    if k<=0:return
    c.save();c.translate(540,y);c.scale(k,k);rr(c,-330,-50,660,100,50,G1);text(c,'@hotel.el.otro.sit',0,17,54,INK);c.restore()
def cap(c,t,items,y=1330):
    for a,b,s,red in items:
        if a<=t<b:
            k=.86+.14*back((t-a)/.14);c.save();c.translate(540,y);c.select_font_face('CapSans');c.set_font_size(92);k*=min(1,960/c.text_extents(s)[4]);c.scale(k,k);text(c,s,0,0,92,RED if red else'#ffffff',stroke=24);c.restore()
def tag(c):rr(c,425,150,230,58,29,hx('#000000',.55));text(c,'Publicidad',540,190,34,'#ffffff')
def iris(c,x,y,r,draw,col=G1):
    if r<=0:return
    c.save();c.arc(x,y,r,0,7);c.clip();draw();c.restore()
    c.new_path();c.arc(x,y,r,0,7);c.set_line_width(16);c.set_source_rgba(*hx(col));c.stroke()
# ---------- 1 piscina ----------
def piscina(c,t):
    L=R['piscina'];a=L[1][0];sw=a+.78;e=L[2][0]-.1
    if t<sw+.45:
        P(c,bg('r',room),1.2+.05*t,-40);z=1+.05*t;c.save();cam(c,z,540,900);j=math.sin(t*41)*2.2 if t<a else 0
        y=1-lin(a,a+.25,t)
        # sombra con ojos detras
        c.save();c.translate(835,640-20*math.sin(t*2));c.move_to(-190,1060);c.line_to(-190,60);c.curve_to(-190,-270,190,-270,190,60);c.line_to(190,1060);c.close_path();c.set_source_rgba(*hx('#0c0a18',.93*y));c.fill()
        c.restore();luna(c,440+j,870,2.4,op=1.1 if t<a else blink(t+.4,2.4),lx=.75 if .5<t<1.1 else 0,ly=-.1,brow=-.9 if t<a else 0,mouth='o' if t<a else'smile',la=[(-62,136),(-116,170),(-60,96)],ra=[(62,136),(116,170),(60,96)] if t<a else[(62,136),(130,120),(170,40)])
        c.restore();lit(c,(.34,.38,.66),[(440,850,480,(.40,.38,.32))],.7,'p1')
        for q in(-1,1):
            x,yy=540+(835+q*62-540)*z,900+(600-20*math.sin(t*2)-900)*z;glow(c,x,yy,90,'#ffe27a',.5*y);ell(c,x,yy,25,29*(1 if blink(t,1.9)>.5 else .1),hx('#ffe27a',y));ell(c,x-8,yy,8,16,hx('#0c0a18',y))
    if t>=sw:
        def d():c.save();cam(c,1.12-.1*lin(sw,sw+1,t),540,1150);pool(c,t);pool_kids(c,t,lin(e-.2,e+.2,t)*215);c.restore()
        r=1500*lin(sw,sw+.45,t)
        d() if t>sw+.45 else iris(c,440,1000,r,d)
    cap(c,t,[(.1,.85,'¿ESTE SITIO',0),(.85,a-.04,'TE DA MIEDO?',1),(a-.04,sw,'MEJOR VÁMONOS',0),(sw,e,'¡AL OTRO SITIO!',1)],1330 if t<sw else 700)
    sign(c,e,t);handle(c,e+.7,t,905)
# ---------- 2 karaoke ----------
def hall():
    s,c=new();fill(c,'#5a5c86')
    for i in range(12):rr(c,i*96,0,40,1420,0,hx('#6a6d9a',.7))
    c.rectangle(0,1400,W,520);c.set_source_rgba(*hx('#4a3140'));c.fill();c.rectangle(0,1370,W,34);c.set_source_rgba(*hx('#7d7fa8'));c.fill()
    return blur(s,6)
def door(c,x,y,w,h,k,frame='#d8c7b0',leaf='#8a5236',dk='#6f3f28',lw=26):
    """hoja con bisagra a la izquierda; k=0 cerrada, 1 abierta"""
    rr(c,x-lw,y-lw,w+2*lw,h+lw,8);rr(c,x,y,w,h,2);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgba(*hx(frame));c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    q=math.cos(k*1.45);e=60*math.sin(k*1.45);X=x+w*q;poly(c,[(x,y),(X,y-e),(X,y+h+e),(x,y+h)],leaf)
    for a,b in((.08,.45),(.52,.92)):poly(c,[(x+w*q*.14,y+h*a),(x+w*q*.86,y+h*a-e*.6),(x+w*q*.86,y+h*b+e*.4),(x+w*q*.14,y+h*b)],dk)
    ell(c,x+w*q*.93,y+h*.49,20*max(q,.3),20,G1)
def karaoke_ad(c,t):
    L=R['karaoke'];a=L[1][0]-.12;e=L[2][0]-.1
    if t<a+.4:
        c.save();z=1+.05*t+1.5*lin(a,a+.4,t)**2;cam(c,z,560,900);P(c,bg('hall',hall),1.1)
        c.save();c.rectangle(330,420,480,960);c.clip();c.translate(200,300);c.scale(.62,.62);karaoke(c,t);c.restore()
        k=lin(a,a+.3,t);door(c,330,420,480,960,k)
        f=.7+.3*math.sin(t*11)
        ell(c,570,1392,250,12,hx('#ff7ad0',f*(1-k)))
        s=1 if t<1.0 else -1
        luna(c,190,1010,1.5,op=1.1,lx=.85,ly=-.2,brow=-.9,mouth='flat' if t<1.1 else'o',la=[(-62,136),(-100,190),(-40,110)],ra=[(62,136),(100,190),(40,110)],bob=math.sin(t*30)*1.5)
        leo(c,935,1080,1.4,op=1.1,lx=-.85,ly=-.2,brow=-.9,mouth='sad',bob=math.sin(t*33+1)*1.5);feet(c,935,1080+318*1.4,1.4);leo(c,935,1080,1.4,op=1.1,lx=-.85,ly=-.2,brow=-.9,mouth='sad',bob=math.sin(t*33+1)*1.5);c.restore()
        lit(c,(.36,.38,.62),[(570,1400,420,(.55,.20,.42)),(540,900,560,(.22,.20,.18))],.7,'k1')
        glow(c,570,1390,330,'#ff5fb8',.28*f)
        if t<a:
            for i in range(3):
                g=(t*.6+i/3)%1;note(c,640+i*70+25*math.sin(t*3+i),1330-g*420,1.0,hx('#ffb0e0',.75*math.sin(g*math.pi)))
    f=lin(a+.2,a+.4,t)
    if f>0:
        c.push_group();karaoke(c,t);c.save();cam(c,1.1-.1*lin(a+.3,a+1,t),540,1000);singers(c,t,lin(e-.15,e+.2,t)*330);c.restore();c.pop_group_to_source();c.paint_with_alpha(f)
        w=1-lin(a+.35,a+.7,t)
        if t<a+.7:fill(c,(1,1,1,.7*w*f))
    cap(c,t,[(.1,1.0,'HABÍA UNA VOZ',0),(1.0,a,'DETRÁS DE LA PUERTA',1),(L[1][0]-.04,e,'¡ERA EL KARAOKE!',1)])
    sign(c,e,t,500,.95);handle(c,e+.7,t,850)
# ---------- 3 puerta dorada ----------
def puerta(c,t):
    L=R['puerta'];a=L[1][0]-.1;e=L[2][0]-.1;fill(c,INK)
    b1,b2=a+.62,a+1.22   # cambios a comida y karaoke
    if t<e+.3:
        z=1+.06*t+.25*lin(a,a+.5,t);c.save();cam(c,z,540,880)
        for i in range(9):diamond(c,(i%3)*540,(i//3)*860+60,250,.10,3)
        X,Y,w,h=210,400,660,980
        c.save();c.rectangle(X,Y,w,h);c.clip()
        if t>a-.05:
            c.translate(X+w/2+55,Y+h/2);c.scale(.68,.68);c.translate(-540,-1060)
            if t<b1:pool(c,t);pool_kids(c,t)
            elif t<b2:food(c,t)
            else:karaoke(c,t);singers(c,t)
            for q in(b1,b2):
                if q<=t<q+.14:fill(c,(1,.95,.8,.7*(1-(t-q)/.14)))
        else:
            fill(c,'#ffe6a6')
        c.restore()
        k=lin(a-.05,a+.4,t);cr=.05*lin(.5,1.6,t)
        door(c,X,Y,w,h,max(k,cr*2.4),G1,'#5a2f33','#3f2027',18)
        ell(c,540,1394,400,14,hx(G2,.8))
        c.restore()
        if t<a:
            glow(c,540+330*z,900,620,'#ffdf94',.6*lin(.4,1.7,t));glow(c,540,1420,480,'#ffdf94',.3*lin(.2,1.5,t))
        else:glow(c,540,880,900,'#ffe2a0',.45*(1-lin(a,a+.6,t)))
        r=random.Random(1)
        for i in range(40):x=r.random()*W;y=(r.random()*H-t*60*(1+i%3))%H;ell(c,x,y,3+i%3,3+i%3,hx(G1,.25+.25*math.sin(t*3+i)))
    f=lin(e-.05,e+.25,t)
    if f>0:
        fill(c,hx(INK,f));c.save();c.push_group()
        for i in range(9):diamond(c,(i%3)*540,(i//3)*860+60,250,.12,3)
        glow(c,540,760,700,G2,.35)
        r=random.Random(1)
        for i in range(40):x=r.random()*W;y=(r.random()*H-t*60*(1+i%3))%H;ell(c,x,y,3+i%3,3+i%3,hx(G1,.3+.25*math.sin(t*3+i)))
        c.pop_group_to_source();c.paint_with_alpha(f);c.restore()
    cap(c,t,[(.1,1.0,'NO TODAS',0),(1.0,a,'LAS PUERTAS DAN MIEDO',1),(a,b1,'PISCINA',0),(b1,b2,'COMIDA',0),(b2,e,'KARAOKE',1)],1590)
    sign(c,e+.05,t,760,1.08);handle(c,e+.7,t,1160)
F=dict(piscina=piscina,karaoke=karaoke_ad,puerta=puerta)
def frame(n,t):
    s,c=new();fill(c,INK);F[n](c,t);tag(c);return arr(s)[:,:,:3].copy()
# ---------- sonido (todo sintetizado, sin musica ajena) ----------
def audio(n,V,out):
    import soundfile as sf
    sr=44100;N=int(DUR*sr);rng=np.random.default_rng(3);L=R[n];tt=lambda d:np.arange(int(d*sr))/sr;f=lambda k:440*2**((k-69)/12)
    v,s0=sf.read(f'{V}/{n}.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/s0,v);m=np.zeros(N)
    def lp(x,q):
        X=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(w/q)**4),len(x))
    def add(x,t,g=1):
        i=max(0,int(t*sr));x=x[:max(0,N-i)];m[i:i+len(x)]+=x*g
    turn=dict(piscina=L[1][0]+.78,karaoke=L[1][0]-.12,puerta=L[1][0]-.1)[n];card=L[2][0]-.1
    x=tt(turn+.1);dr=sum(np.sin(2*np.pi*(f(k)+.2*np.sin(x*2))*x) for k in(33,34,45))*np.minimum(1,x*8)*np.minimum(1,(turn+.1-x)*8);add(dr,0,.05)
    for i,k in enumerate((76,75,76,72)):y=tt(1);add(np.sin(2*np.pi*f(k)*y)*np.exp(-y*4),i*.42,.05)
    y=tt(.6);add(lp(rng.normal(size=len(y)),2500)*(y/.6)**3,turn-.6,.4);y=tt(.35);add(lp(rng.normal(size=len(y)),4000)*np.exp(-y*9),turn,.3)
    bt=.25;ch=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];k=0
    while turn+k*bt<DUR-.3:
        q=turn+k*bt;c=ch[(k//4)%4];y=tt(.5);add(np.sin(2*np.pi*f(c[k%3]+12)*y+.8*np.sin(2*np.pi*f(c[k%3]+12)*2*y)*np.exp(-y*12))*np.exp(-y*7),q,.055)
        if k%4==0:y=tt(.45);add(np.sin(2*np.pi*f(c[0]-24)*y)*np.exp(-y*4),q,.13)
        if k%2==0:y=tt(.18);add(np.sin(2*np.pi*(50*y+6*(1-np.exp(-y*40))))*np.exp(-y*18),q,.22)
        else:y=tt(.06);h=rng.normal(size=len(y));add((h-lp(h,6000))*np.exp(-y*70),q,.06)
        k+=1
    if n=='piscina':y=tt(.9);add(lp(rng.normal(size=len(y)),3000)*np.exp(-y*4.5),turn+.12,.45)
    if n=='karaoke':
        for i in range(5):y=tt(.4);add(np.sin(2*np.pi*f((67,69,72,69,67)[i])*y+5*np.sin(2*np.pi*5.5*y)*.25)*np.sin(np.pi*y/.4),i*.42+.1,.03)
    if n=='puerta':y=tt(1.2);ph=np.cumsum(80+40*np.sin(y*3))/sr;z=((ph%1)<.08)*1.-.08;add((lp(z,2400)-lp(z,350))*np.sin(np.pi*y/1.2),.6,.22)
    for i,k in enumerate((72,76,79,84)):y=tt(1.4);add(np.sin(2*np.pi*f(k)*y)*np.exp(-y*3.5),card+i*.07,.07)
    env=lp(np.abs(v),5);env/=env.max();m*=1-.4*np.clip(env*2,0,1);m*=np.clip((DUR-np.arange(N)/sr)/.4,0,1)
    mix=v*1.5+m*.8;sf.write(out+'.wav',mix/abs(mix).max()*.85,sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.wav','-af','loudnorm=I=-14:TP=-2:LRA=9','-ar','44100','-c:a','aac','-b:a','192k',out+'.m4a'],check=True)
if __name__=='__main__':
    n,V=sys.argv[1:3]
    if len(sys.argv)>3:
        T_=[float(x) for x in sys.argv[3:]];cv2.imwrite(f'{V}/{n}.png',np.hstack([cv2.resize(frame(n,q),(432,768),interpolation=cv2.INTER_AREA) for q in T_]));sys.exit()
    o=f'{V}/{n}';audio(n,V,o)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i {o}.m4a -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -t {DUR} -movflags +faststart {D}/{n}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(DUR*30)):p.stdin.write(frame(n,i/30).tobytes())
    p.stdin.close();assert p.wait()==0
