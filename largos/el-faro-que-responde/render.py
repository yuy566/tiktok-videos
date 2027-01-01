# python3 render.py k n  -> seg{k}.mp4 (24 fps)
import sys,subprocess;from planos import *
FPS=24
def main(k,n,d):
    N=int(TOT*FPS);a,b=N*k//n,N*(k+1)//n
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -r {FPS} -i - -vf format=yuv420p -c:v libx264 -crf 19 -preset veryfast -threads 2 -g 48 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {d}/seg{k:02d}.mp4'.split(),stdin=subprocess.PIPE)
    s=S.Surface(W,H);import numpy as np;buf=np.empty((H,W,4),np.uint8)
    for f in range(a,b):
        cuadro(s.getCanvas(),f/FPS,f);s.readPixels(S.ImageInfo.Make(W,H,S.kRGBA_8888_ColorType,S.kPremul_AlphaType),buf,W*4);p.stdin.write(buf.tobytes())
        if (f-a)%240==0:print(k,f-a,b-a,flush=True)
    p.stdin.close();assert p.wait()==0;print('OK',k,flush=True)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
