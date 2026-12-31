import sys,time;from arte import *
def go(name,fn,z=.5):
    s=S.Surface(int(W*z),int(H*z));c=s.getCanvas();c.scale(z,z);t0=time.time();fn(c);print(name,round(time.time()-t0,3));return s.makeImageSnapshot()
F1=[('noche',lambda c:mar(c,3,'noche',norte=1)),('torm',lambda c:mar(c,3.6,'tormenta',bt=dict(x=1450,s=.2,i=3),ray=.3)),('niebla',lambda c:mar(c,8,'niebla',norte=1)),('alba',lambda c:mar(c,5,'alba',sur=1)),
('cup',lambda c:(cupula(c,3,'noche',norte=1),persona(c,900,400,.72,'nora',2,back=True,hold=linterna(1),ra=((150,230),(120,120))))),
('coc',lambda c:(cocina(c,3),persona(c,700,430,.8,'nora',2,bo='o',op=1.1,lit=.7,legs=True),persona(c,1150,380,.85,'abuelo',2,lx=-.5,lit=.7))),
('muelle',lambda c:(muelle(c,3),persona(c,500,420,.75,'martin',1,'alba',bo='s'),persona(c,250,440,.72,'nora43',1,'alba',scarf=True,bo='S'))),
('playa',lambda c:(playa(c,3,b=1),persona(c,420,480,.7,'nora',2,'alba',lx=.6))),
('cara',lambda c:(fondo(c,'a',lambda k:cupula(k,3,'tormenta'),1),persona(c,960,480,2.6,'nora',2,'tormenta',lx=.4,op=1.15,brow=-1,bo='o',legs=False,lit=.3)))]
if __name__=='__main__':
    im=[go(*f) for f in F1];s=S.Surface(1920*3//2,1080*3//2)
    for i,m in enumerate(im):s.getCanvas().drawImage(m,(i%3)*960,(i//3)*540)
    s.makeImageSnapshot().save('/tmp/claude-0/s/201451234021/scratchpad/p.jpg',S.kJPEG)
