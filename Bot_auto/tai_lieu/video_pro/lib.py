import cv2,glob,os,numpy as np,bisect
D='/private/tmp/claude-501/s/756992140192/scratchpad/pro/pt/'
F={};T={}
def nap(v):
    if v not in F:
        F[v]=sorted(glob.glob(D+'kh/%s/*.jpg'%v)); T[v]=[int(os.path.basename(f)[:-4])/1000 for f in F[v]]
    return F[v],T[v]
def anh(v,t):
    f,ts=nap(v); i=max(0,bisect.bisect_right(ts,t)-1); return cv2.imread(f[i]),ts[i]
def o(im,c,r): return im[40+r*40:80+r*40,c*40:c*40+40]
