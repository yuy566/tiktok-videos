# Tres propuestas de 7 s en el estilo «cómic de noche». Uso: python3 ads.py <piscina|karaoke|puerta> <carpeta voz> [segundos -> hoja png]
import sys,json,subprocess
from dibujo import *
import dibujo
os.chdir(D);R=json.load(open('tiempos.json'));DUR=7.0
def lin(a,b,t):return ss((t-a)/(b-a))
def cam(c,z,cx=280,cy=480,dx=0,dy=0):c.translate(cx+dx,cy+dy);c.scale(z,z);c.translate(-cx,-cy)
def bl(t,p=2.6):x=(t+.9)%p;return 1 if x>.14 else .1
NOCHE=(.40,.43,.66);DIA=(.93,.90,.84)
# ---------- fondos ----------
def cuarto(c):
    sc(c,'#3d4f8f');c.paint()
    for i in range(8):c.rectangle(i*72,0,34,1000);sc(c,(.35,.45,.8,.18));c.fill()
    c.rectangle(330,70,190,330);sc(c,'#22305f');c.fill();el(c,450,150,30,30);sc(c,'#f2f0d8');c.fill()
    for p in([(425,70),(425,400)],[(330,235),(520,235)]):ln(c,p,12,'#7d89b8')
    rr(c,40,120,110,150,4,'#28345f');el(c,95,190,30,30);sc(c,'#6f8fd0');c.fill()
    for i,k in enumerate(('#a34a48','#c79a45','#4d8a78','#7a5aa0','#a34a48')):rr(c,14+i*26,350-(i%3)*12,22,90+(i%3)*12,2,k)
    c.rectangle(0,440,190,14);sc(c,'#4a3530');c.fill()
def pasillo(c):
    sc(c,'#4a558c');c.paint()
    for i in range(12):c.rectangle(i*50,0,22,760);sc(c,(.3,.4,.72,.35));c.fill()
    c.rectangle(0,752,560,300);sc(c,'#5a4038');c.fill();c.rectangle(0,738,560,18);sc(c,'#8a8fb5');c.fill()
    for i in range(9):ln(c,[(280+(i-4)*60,752),(280+(i-4)*150,1000)],2.4,'#33231f')
def patio(c):
    grad(c,0,0,0,420,[(0,'#5fb0d4'),(1,'#d9ecdf')]);c.paint();el(c,345,125,44,44);sc(c,'#fff3c4');c.fill()
    c.rectangle(0,235,560,240);sc(c,'#e0b083');c.fill();c.rectangle(0,218,560,24);sc(c,'#a8573a');c.fill();c.rectangle(0,346,560,8);sc(c,'#b8794f');c.fill()
    for i in range(5):
        x=20+i*112;rr(c,x,262,62,66,4,'#f6e6cc');rr(c,x+7,269,48,52,2,'#4f8299');rr(c,x-3,372,70,110,28,'#f6e6cc');rr(c,x+5,382,54,100,22,'#7a4630')
    c.rectangle(0,462,560,540);sc(c,'#6fa257');c.fill()
    for i in range(14):el(c,i*44,466,34,24);sc(c,'#477f42');c.fill()
def escenario(c):
    grad(c,0,0,0,1000,[(0,'#31145e'),(.6,'#7a2190'),(1,'#3a1450')]);c.paint()
    for i in range(8):c.rectangle(i*72,0,34,720);sc(c,(.75,.25,.85,.28));c.fill()
    r=random.Random(3)
    for i in range(36):el(c,r.random()*560,r.random()*640,8+r.random()*13,8+r.random()*13);sc(c,hx(('#ff5fb0','#ffb84a','#58d0ff')[i%3],.55));c.fill()
def comedor(c):
    sc(c,'#d9c08e');c.paint()
    for i in range(12):
        for j in range(18):
            if(i+j)%2:c.rectangle(i*48,j*48,48,48);sc(c,(.95,.88,.7,.35));c.fill()
    rr(c,330,60,190,240,4,'#7a4c30');rr(c,344,74,162,212,2,'#a9d5e2');rr(c,30,90,200,130,4,'#3f7466');c.rectangle(0,610,560,400);sc(c,'#8a5a38');c.fill()
# ---------- objetos ----------
def manija(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,0,46,46);ink(c,'#a8622a',4.6);el(c,0,0,31,31);ink(c,'#c67a36',2.6)
    for a in(-34,34):el(c,0,a*1.07,4,4);sc(c,K);c.fill()
    c.rotate(rot);sp(c,[(16,-15),(-60,-24),(-126,-14),(-150,2),(-128,20),(-60,8),(16,17)]);ink(c,'#c67a36',4.6);ln(c,[(-120,-6),(-60,-14),(-6,-9)],3.4,'#eeb26e');c.restore()
def hoja(c,x,y,w,h,k=0,col='#8d8a9c',dk='#77748a',lw=5):
    q=math.cos(k*1.4);e=34*math.sin(k*1.4);X=lambda a:x+w*q*a;Y=lambda b,a:y+h*b+(2*b-1)*e*a
    pl(c,[(X(0),Y(0,0)),(X(1),Y(0,1)),(X(1),Y(1,1)),(X(0),Y(1,0))]);ink(c,col,lw,lambda:luz(c,X(1),y+h*.6,w*.6,'#ffffff',.08))
    for a,b in((.07,.44),(.54,.93)):pl(c,[(X(.14),Y(a,.14)),(X(.84),Y(a,.84)),(X(.84),Y(b,.84)),(X(.14),Y(b,.14))]);ink(c,dk,4)
def marco(c,x,y,w,h,dentro=None,b=26,col='#6b6780'):
    pl(c,[(x-b,y-b),(x+w+b,y-b),(x+w+b,y+h),(x-b,y+h)]);ink(c,col,5);c.rectangle(x,y,w,h);ink(c,'#0c0a16',5,dentro)
def nota(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s)
    for lw,k in((13,K),(6,col)):
        el(c,0,0,12+lw*.3-2,9+lw*.3-2,-.35);sc(c,k);c.fill();ln(c,[(11,-3),(11,-52)],lw*.8,k);ln(c,[(11,-52),(31,-40)],lw,k)
    c.restore()
def mic(c):
    rr(c,-22,-190,44,330,16);ink(c,'#3a3540',4.6,lambda:(c.rectangle(6,-300,80,600),sc(c,(0,0,0,.35)),c.fill()));el(c,0,-222,50,54)
    def g():
        for i in range(-6,7):ln(c,[(i*14-60,-290),(i*14+60,-150)],1.8,hx(K,.55));ln(c,[(i*14+60,-290),(i*14-60,-150)],1.8,hx(K,.55))
        el(c,-18,-244,14,10,-.6);sc(c,(1,1,1,.5));c.fill()
    ink(c,'#aeb2bd',4.6,g);rr(c,-30,-178,60,17,5);ink(c,'#d9a441',3.4)
def salpica(c,x,y,t,n=12,s=1):
    for i in range(n):
        g=(t*1.2+i/n)%1;a=math.pi*(.12+.76*((i*.37)%1));X=x+math.cos(a)*105*g*s;Y=y-math.sin(a)*190*g*s+175*g*g*s;el(c,X,Y,7*(1-g)+2,9*(1-g)+2);ink(c,'#d7f1f4',2.2)
def agua(c,t,y):
    c.new_path();c.move_to(-60,y)
    for i in range(0,18):c.line_to(-60+i*40,y+5*math.sin(t*3+i*1.3))
    c.line_to(640,1100);c.line_to(-60,1100);c.close_path()
    def d():
        for j in range(9):
            for i in range(6):
                x=i*120-40+(j%2)*60+10*math.sin(t*1.6+j);Y=y+34+j*46;w=26+12*math.sin(t*2+i*2+j);ln(c,[(x-w,Y),(x-w*.3,Y-7),(x+w*.3,Y+3),(x+w,Y-4)],3.6,(.85,1,1,.5))
        c.rectangle(400,y-20,300,900);sc(c,(.02,.12,.3,.16));c.fill()
    ink(c,'#2f9fbf',4.6,d)
def flotador(c,x,y,rx,ry,front):
    c.save();a0,a1=(0,math.pi) if front else(math.pi,2*math.pi)
    def arco(w,col,a,b):c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,a,b);c.restore();c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(w);sc(c,col);c.stroke()
    arco(55,K,a0,a1)
    for i in range(6):arco(46,'#d8443c' if i%2 else'#efe6d6',a0+i*math.pi/6,a0+(i+1)*math.pi/6)
    c.restore()
# ---------- planos ----------
def p_miedo(c,t,u,m='open',cerca=0):
    """chico asustado; una figura pálida detrás"""
    fondo(c,'cuarto',cuarto,16,1.08);c.save();cam(c,1.0+.05*u,280,420)
    c.save();c.translate(0,3*math.sin(t*1.7));cara(c,446,262,.62,'palido',op=.1,m='flat',side=1);c.restore()
    j=math.sin(t*43)*1.1;cara(c,232+j,440,.98,'chico',lx=.0 if u<.45 else .8,op=1.12,m=m,ceja=-.9,side=1);c.restore()
    acabado(c,'miedo',(.44,.46,.68),[(200,430,230,(.26,.20,.12))])
def p_palido(c,t,u):
    fondo(c,'cuarto',cuarto,22,1.5);c.save();cam(c,1.0+.16*u,280,420);cara(c,280,350,1.62,'palido',op=.1 if u<.5 else min(1,(u-.5)/.12),m='flat',side=1);c.restore()
    acabado(c,'palido',(.42,.44,.62),[(230,600,300,(.34,.24,.10))],.7)
def p_manija(c,t,u,gira,col='#ffcf7a'):
    """mano que baja la manija; se abre una rendija de luz"""
    k=ss(gira);c.save();cam(c,1.04+.1*u,280,480);sc(c,'#3b4270');c.paint();pl(c,[(400,-60),(620,-60),(620,1100),(400,1100)]);ink(c,'#6b6780',5)
    c.rectangle(392-46*k,-60,16+46*k,1200);sc(c,'#fff0c0' if k>0 else K);c.fill();hoja(c,-240,-40,630-44*k,1090,0)
    c.save();c.translate(-44*k,0);manija(c,322,470,1.28,-.42*k);X,Y=322-96,470+30*k;puno(c,X,Y+18,.72,-.1-.12*k,1,None,1,'#2f7d58');c.restore();c.restore()
    acabado(c,'manija',(.50,.50,.70),[(240,480,260,(.32,.26,.16))])
    if k>0:luz(c,392,470,460,col,.6*k)
def p_piscina(c,t,u,dy=0):
    fondo(c,'patio',patio,7,1.05-.03*u);b=math.sin(t*2.6)*5;c.save();c.translate(0,dy);w=math.sin(t*8)*12;agua(c,t,560)
    sp(c,[(-60,556),(100,548),(300,552),(620,546),(620,566),(300,572),(100,568),(-60,576)]);ink(c,'#ead9b8',4)
    # chico: sumergido hasta el pecho
    c.save();c.rectangle(-50,-400,800,1120+b);c.clip();cara(c,404,440+b,.62,'chico',lx=-.35,op=bl(t),m='grin',ceja=-.15,t=t,arms=[[(-190,350),(-265,200),(-250+w,20)],[(190,350),(265,190),(238+w,10)]]);c.restore()
    el(c,404,720+b,150,17);ink(c,'#8fd6df',3.4);salpica(c,290,718,t,9,.9);salpica(c,520,718,t+.4,9,.9)
    flotador(c,165,742+b,142,44,0);c.save();c.rectangle(-200,-400,800,1150+b);c.clip();cara(c,165,520-b,.66,'chica',lx=.35,op=bl(t+1),m='grin',ceja=-.1,side=1,arms=[[(-150,330),(-230,220),(-226-w,60)]]);c.restore();flotador(c,165,742+b,142,44,1);c.restore()
    acabado(c,'dia',(.92,.89,.82),[(430,140,330,(.12,.10,.02))],.38)
def p_puertaluz(c,t,u,abre=0,g=1):
    """puerta con luz rosa por debajo"""
    f=.7+.3*math.sin(t*11);fondo(c,'pasillo',pasillo,3,1.05)
    def d():
        c.save();c.translate(100,60);c.scale(.72,.72);p_karaoke(c,t,1,0,0);c.restore()
    marco(c,160,215,250,540,d if abre>0 else None);hoja(c,160,215,250,540,abre,'#8a5a48','#704636')
    if abre<.3:manija(c,374,490,.42)
    if g:
        el(c,285,758,150,9);sc(c,hx('#ff8ad6',f*(1-abre)));c.fill()
def p_voz(c,t,u):
    c.save();cam(c,1.0+.07*u,285,560);p_puertaluz(c,t,u);c.restore();cara(c,92,590,.56,'chica',lx=.85,op=1.05,m='flat',ceja=-.9,side=-1);cara(c,472,580,.58,'chico',lx=-.85,op=1.05,m='open',ceja=-.9,side=1)
    acabado(c,'voz',(.42,.42,.64),[(285,770,230,(.55,.14,.36))])
    for i in range(3):
        g=(t*.6+i/3)%1;c.push_group();nota(c,240+i*48+12*math.sin(t*3+i),700-g*300,.9,'#ff9fdc');c.pop_group_to_source();c.paint_with_alpha(math.sin(g*math.pi))
def p_escucha(c,t,u):
    fondo(c,'pasillo',pasillo,14,1.3);c.save();cam(c,1+.08*u,300,430);cara(c,285+math.sin(t*41),420,1.12,'chico',lx=.85,op=1.12,m='open' if u<.5 else'o',ceja=-.95,side=-1);c.restore()
    acabado(c,'escucha',(.42,.42,.64),[(500,560,300,(.52,.16,.36))])
def p_karaoke(c,t,todos=1,dy=0,fin=1):
    fondo(c,'esc',escenario,12,1.05)
    for i,(x,k) in enumerate(((60,'#ff4fa8'),(215,'#ffb84a'),(365,'#49c8ff'),(505,'#8dff7a'))):
        c.save();c.translate(x,-20);c.rotate(.3*math.sin(t*2.1+i*1.7));grad(c,0,0,0,800,[(0,hx(k,.6)),(1,hx(k,0))]);c.move_to(-8,0);c.line_to(8,0);c.line_to(115,800);c.line_to(-115,800);c.close_path();c.fill();c.restore()
    for i in range(6):
        g=(t*.45+i/6)%1;c.push_group();nota(c,70+(i*173)%430+16*math.sin(t*3+i),660-g*440,1.0,('#ffd36b','#ff8fc8','#8fe4ff')[i%3]);c.pop_group_to_source();c.paint_with_alpha(math.sin(g*math.pi))
    b=abs(math.sin(t*6.2))*8;w=math.sin(t*12)*12;m='sing' if int(t*6)%3 else'o';c.save();c.translate(0,dy)
    cara(c,285,400-b,.86,'mujer',op=bl(t,3) if int(t*1.6)%3 else .1,m=m,ceja=-.35,side=1,rot=.05*math.sin(t*3.1))
    puno(c,352,640-b,.56,-.16,1,lambda:mic(c),1,'#a8324a')
    if todos:
        cara(c,92,772-b*.8,.52,'chica',lx=.5,ly=-.3,op=bl(t+1),m='grin',ceja=-.1,side=-1,arms=[[(-150,330),(-215,190),(-190+w,10)]])
        cara(c,482,765-b*.6,.52,'chico',lx=-.5,ly=-.3,op=bl(t),m='grin',ceja=-.1,side=1,arms=[[(190,350),(262,190),(225+w,-10)]])
    c.restore()
    if fin:acabado(c,'kar',(.80,.74,.86),[(285,420,300,(.22,.16,.10))],.5)
def plato(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,14,190,52);sc(c,(.1,.05,.03,.5));c.fill();el(c,0,0,186,52);ink(c,'#ece7dc',4.6);el(c,0,-3,146,37);ink(c,'#d6d0c4',2.6);r=random.Random(8)
    for i in range(9):sp(c,[(-116+i*8,-4),(-104+i*8,-20+(i%3)*8),(-60+i*8,-16+(i%3)*8),(-70+i*8,6)]);ink(c,'#7fae55',2)
    for i in range(16):
        a=r.random()*6.28;q=r.random()**.6;X,Y=q*88*math.cos(a)+10,-20+q*22*math.sin(a);pl(c,[(X-17,Y-9),(X+11,Y-14),(X+19,Y+3),(X-9,Y+11)]);ink(c,'#f4ead8',2.6)
    for i in range(7):ln(c,[(-54+i*22,-46+(i%2)*10),(-40+i*22,-56+(i%3)*8),(-22+i*22,-42)],4,'#9b4a7c')
    for i in range(6):el(c,-46+i*22,-22+(i%3)*9,5,4);sc(c,'#d8362e');c.fill()
    for i in range(2):el(c,104,-10+i*17,25,13,.2);ink(c,'#e08a3c',2.8)
    c.restore()
def p_comida(c,t,u):
    fondo(c,'com',comedor,12,1.05);b=math.sin(t*4)*4;cara(c,175,415+b,.74,'chica',lx=.2,ly=.6,op=1,m='smile',ceja=-.2,side=-1);cara(c,412,385-b,.72,'chico',lx=-.2,ly=.6,op=1,m='grin',ceja=-.2)
    pl(c,[(-20,660),(580,660),(580,1100),(-20,1100)]);ink(c,'#7a4c30',4.6,lambda:[ln(c,[(-20,690+i*60),(580,690+i*60)],2.4,'#573420') for i in range(7)]);plato(c,285,812-20*(1-ss(u*4)),1.28,t)
    acabado(c,'comi',(.90,.84,.76),[(280,480,300,(.12,.10,.04))],.42)
def p_corredor(c,t,u,abre=0,dentro=None):
    """puerta al fondo de un pasillo, con su marco repetido"""
    c.save();cam(c,1+.09*u+1.05*ss(abre)**2,280,500);sc(c,'#2b3157');c.paint()
    cols=('#3e4a80','#4a4372','#2f5a63')
    for i in range(4):
        q=i/4;x=20+q*145;y=20+q*170;w=560-2*x;h=960-q*225-y;pl(c,[(x-30,y-30),(x+w+30,y-30),(x+w+30,y+h),(x-30,y+h)]);ink(c,cols[i%3],5);c.rectangle(x,y,w,h);ink(c,('#343c6b','#39345f','#264a55')[i%3],5)
    pl(c,[(-40,1000),(600,1000),(410,770),(150,770)]);ink(c,'#4a3530',4,lambda:[ln(c,[(280+i*30,770),(280+i*90,1000)],2.4,'#2c1f1c') for i in range(-4,5)])
    marco(c,165,235,230,535,dentro if abre>0 else(lambda:(c.paint())) and None,20);r=.03*lin(.5,1.6,t) if not abre else abre
    if not abre:c.rectangle(385,238,12,530);sc(c,'#ffe2a0');c.fill()
    hoja(c,165,235,230,535,max(r*4 if not abre else abre,.0),'#8a5a48','#704636')
    if not abre:manija(c,362,510,.36)
    c.restore()
# ---------- cierre ----------
def cierre(c,t,e,y=585):
    """rótulo final como el de la serie. Sustituir el nombre por el logo real cuando lo envíen"""
    k=lin(e-.05,e+.3,t)
    if k<=0:return
    grad(c,0,y-130,0,y+50,[(0,(.03,.03,.07,0)),(1,(.03,.03,.07,.95*k))]);c.rectangle(0,y-130,560,1000);c.fill()
    q=back((t-e)/.3);c.save();c.translate(280,y+40);c.scale(q,q)
    if q>0:text(c,'HOTEL',0,-52,30,'#ffd23e');negra(c,'EL OTRO SITIO',0,10,61,'#ffffff')
    c.restore();w=205*lin(e+.2,e+.5,t)
    if w>1:ln(c,[(280-w,y+76),(280+w,y+76)],5,'#e8222e')
    for i,(s,z,col) in enumerate((('PISCINA · RESTAURANTE · KARAOKE',24,'#ffd23e'),('SUNAMPE, CHINCHA',32,'#ffffff'))):
        a=lin(e+.35+i*.18,e+.6+i*.18,t)
        if a>0:c.push_group();negra(c,s,280,y+118+i*46,z,col);c.pop_group_to_source();c.paint_with_alpha(a)
    q=back((t-e-.8)/.3)
    if q>0:
        c.save();c.translate(280,y+218);c.scale(q,q);etiqueta(c,'@hotel.el.otro.sit',0,0,'#ffd23e',K,-.02,30);c.restore()
def corte(c,t,q):
    if q<=t<q+.13:sc(c,(1,.96,.85,.75*(1-(t-q)/.13)));c.paint()
def piscina(c,t):
    L=R['piscina'];a,e=L[1][0],L[2][0]-.1;x1,x2=.78,a-.06;sw=a+.85
    if t<x1:p_miedo(c,t,t/x1)
    elif t<x2:p_palido(c,t,(t-x1)/(x2-x1))
    elif t<sw:p_manija(c,t,(t-x2)/(sw-x2),(t-x2-.3)/(sw-x2-.35))
    else:c.save();cam(c,1.1-.1*lin(sw,sw+.8,t),280,560);p_piscina(c,t,t-sw,-75*lin(e-.1,e+.35,t));c.restore()
    corte(c,t,sw);return e,(x1,x2,sw),[(.1,x1,'¿ESTE SITIO','w'),(x1,x2,'TE DA MIEDO?','r'),(x2,sw,'MEJOR VÁMONOS','w'),(sw,e,'¡AL OTRO SITIO!','y')],sw
def karaoke(c,t):
    L=R['karaoke'];a,e=L[1][0]-.08,L[2][0]-.1;x1=.95;x2=min(a-.55,1.75)
    if t<x1:p_voz(c,t,t/x1)
    elif t<x2:p_escucha(c,t,(t-x1)/(x2-x1))
    elif t<a:p_manija(c,t,(t-x2)/(a-x2),(t-x2-.12)/(a-x2-.12),'#ff8ad6')
    else:c.save();cam(c,1.12-.12*lin(a,a+.7,t),285,480);p_karaoke(c,t,1);c.restore()
    corte(c,t,a);return e,(x1,x2,a),[(.1,x1,'HABÍA UNA VOZ','w'),(x1,a,'DETRÁS DE LA PUERTA','r'),(a,e,'¡ERA EL KARAOKE!','y')],a
def puerta(c,t):
    L=R['puerta'];a,e=L[1][0]-.08,L[2][0]-.1;x1=a-.42;b1,b2=a+.62,a+1.2
    if t<x1:
        p_corredor(c,t,t/x1);
        cara(c,122,588,.62,'chico',lx=.6,ly=-.3,op=1.08,m='open',ceja=-.9,side=-1)
        acabado(c,'corr',(.44,.44,.66),[(300,500,230,(.36,.27,.12))]);luz(c,390,500,240,'#ffd98a',.35*lin(.4,1.4,t))
    elif t<a:p_manija(c,t,(t-x1)/(a-x1),(t-x1-.08)/(a-x1-.08))
    elif t<b1:p_piscina(c,t,t-a)
    elif t<b2:p_comida(c,t,t-b1)
    else:p_karaoke(c,t)
    for q in(a,b1,b2):corte(c,t,q)
    return e,(x1,a,b1,b2),[(.1,.95,'NO TODAS LAS PUERTAS','w'),(.95,a,'DAN MIEDO.','r'),(a,b1,'PISCINA','y'),(b1,b2,'COMIDA','y'),(b2,e,'KARAOKE','y')],a
F=dict(piscina=piscina,karaoke=karaoke,puerta=puerta)
def frame(n,t):
    s,c=lienzo();sc(c,'#0b0a14');c.paint();c.save();r=F[n](c,t);c.restore();e,cuts,S,alegre=r
    cierre(c,t,e);sub(c,t,S);ok=t>=alegre;p=min(1,t/alegre);hud(c,t,f"MIEDO {0 if ok else 7+int(p*2.99)}",'' if t>e else '11:00 MAÑANA' if ok and n!='karaoke' and not(n=='puerta' and t>=cuts[3]) else '21:00 KARAOKE' if ok else'03:33 NOCHE',0 if ok else 1);return arr(s)[:,:,:3].copy()
def hoja_png(n,V,T_):cv2.imwrite(f'{V}/{n}.png',np.hstack([cv2.resize(frame(n,q),(432,768),interpolation=cv2.INTER_AREA) for q in T_]))
# ---------- sonido (todo sintetizado, sin musica ajena) ----------
def audio(n,V,out):
    import soundfile as sf
    sr=44100;N=int(DUR*sr);rng=np.random.default_rng(3);L=R[n];tt=lambda d:np.arange(int(d*sr))/sr;f=lambda k:440*2**((k-69)/12)
    v,s0=sf.read(f'{V}/{n}.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/s0,v);m=np.zeros(N)
    def lp(x,q):
        X=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(w/q)**4),len(x))
    def add(x,t,g=1):
        i=max(0,int(t*sr));x=x[:max(0,N-i)];m[i:i+len(x)]+=x*g
    turn=dict(piscina=L[1][0]+.85,karaoke=L[1][0]-.08,puerta=L[1][0]-.08)[n];card=L[2][0]-.1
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
    subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-c:a','aac','-b:a','192k',out+'.m4a'],check=True)
if __name__=='__main__':
    n,V=sys.argv[1:3]
    if len(sys.argv)>3:
        hoja_png(n,V,[float(x) for x in sys.argv[3:]]);sys.exit()
    o=f'{V}/{n}';audio(n,V,o)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i {o}.m4a -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -t {DUR} -movflags +faststart {D}/{dict(piscina=1,karaoke=2,puerta=3)[n]}-{n}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(DUR*30)):p.stdin.write(frame(n,i/30).tobytes())
    p.stdin.close();assert p.wait()==0
