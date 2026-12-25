import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine'),os.path.dirname(os.path.abspath(__file__))]
from scenes import *;import sys
q=[float(x) for x in sys.argv[1:]];R=[]
for k in q:
    fs=[cv2.resize(frame(ST[i]+(ST[i+1]-ST[i])*k),(324,576),interpolation=cv2.INTER_AREA) for i in range(len(A))]
    R+=[np.hstack(fs[:5]),np.hstack(fs[5:10]),np.hstack(fs[10:15])]
cv2.imwrite('st.png',np.vstack(R));print([round(x,1) for x in ST])
