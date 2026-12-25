import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.getcwd()]
import sys,subprocess,os
from scenes import *
a,b=int(sys.argv[1]),int(sys.argv[2]);cv2.setNumThreads(1);o=f'seg{a}.mp4'
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 tmp_{o}'.split(),stdin=subprocess.PIPE)
for n in range(a,b):p.stdin.write(cv2.cvtColor(frame(n/30),cv2.COLOR_BGR2RGB).tobytes())
p.stdin.close();assert p.wait()==0;os.rename('tmp_'+o,o)
