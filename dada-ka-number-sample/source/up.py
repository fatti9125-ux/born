# up.py clips... : clip/<n>/*.png -> big/<n>/*.jpg at film width 1920 (cartoon line sharpener), colours locked to the first frame
import sys,os,glob,time,numpy as np,cv2,openvino as ov
c=ov.Core();M={};t=time.time()
def net(h,w):
    if (h,w) not in M: m=c.read_model('ref/av3.onnx');m.reshape([1,3,h,w]);M[h,w]=c.compile_model(m,'CPU',{'INFERENCE_PRECISION_HINT':'bf16','PERFORMANCE_HINT':'LATENCY'})
    return M[h,w]
lo=lambda i:cv2.GaussianBlur(cv2.resize(i,(i.shape[1]//8,i.shape[0]//8),interpolation=cv2.INTER_AREA),(0,0),6)
def despeck(V):
    # remove tiny blobs that flash up for a few frames: compare each frame with the median of its neighbours in time
    O=V.copy();N=len(V)
    for k in range(N):
        a=max(0,min(k-5,N-11));W_=V[a:a+11];med=np.median(W_[:,::1],0).astype(np.uint8);d=np.abs(V[k].astype(int)-med).max(2);m=(d>16).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));c,l,s,_=cv2.connectedComponentsWithStats(m)
        big=np.isin(l,1+np.nonzero(s[1:,4]>420)[0]).astype(np.uint8);near=cv2.dilate(big,np.ones((25,25),np.uint8));keep=np.zeros(c,bool)
        for j in range(1,c):
            if s[j,4]<=420 and not near[l==j].any(): keep[j]=True
        z=cv2.GaussianBlur(cv2.dilate(keep[l].astype(np.uint8),np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.2)[:,:,None];O[k]=(V[k]*(1-z)+med*z).round().astype(np.uint8)
    return O
for n in sys.argv[1:]:
    F=sorted(glob.glob(f'clip/{n}/*.png'));os.makedirs(f'big/{n}',exist_ok=True);m0=None
    V=despeck(np.stack([cv2.imread(f) for f in F]))
    for q_,f in enumerate(F):
        o=f'big/{n}/{os.path.basename(f)[:-4]}.jpg'
        i=V[q_].astype(np.float32)/255;m=i.reshape(-1,3).mean(0)
        if m0 is None: m0=m
        i=(i*(1+(.7*(m0/np.maximum(m,1e-3)-1)).clip(-.12,.12))).clip(0,1)          # keep exposure steady through the clip
        if os.path.exists(o): continue
        y=net(*i.shape[:2])(i[None].transpose(0,3,1,2)[:,::-1].astype(np.float32))[0][0][::-1].transpose(1,2,0);W=1920;y=cv2.resize(y,(W,round(W*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(o,(y.clip(0,1)*255).round().astype(np.uint8),[1,97])
    print(n,len(F),round(time.time()-t),flush=True)
