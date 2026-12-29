import cv2,numpy as np,sys,os
B=sys.argv[1]
def ash(n,eyes,out,desat=.8,col=(1.05,1.0,.94),align=None,skinlo=None,cracks=1,seed=5):
    im=cv2.imread(f'{B}/cut/{n}.png',-1);k=2.5;rgb=im[:,:,:3].astype(np.float32)
    hs=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV);sk=((hs[:,:,0]<18)|(hs[:,:,0]>172))&(hs[:,:,1]>45)&(hs[:,:,1]<175)&(hs[:,:,2]>45);sk=sk.astype(np.uint8)
    yy=np.arange(im.shape[0])[:,None];sk[(yy>skinlo*k).repeat(im.shape[1],1)]=0
    sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5)));sk=cv2.morphologyEx(sk,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.GaussianBlur(sk.astype(np.float32),(0,0),2)[:,:,None]
    g=rgb.mean(2,keepdims=True)*np.array(col);new=rgb*(1-desat)+g*desat
    if cracks:
        r=np.random.default_rng(seed);L=np.zeros(im.shape[:2],np.uint8);S=2
        for (x,y,R) in eyes:
            for a in np.arange(0,2*np.pi,.62):
                a+=r.uniform(-.2,.2);p=np.array([x*k+np.cos(a)*R*k*1.55,y*k+np.sin(a)*R*k*1.45]);w=4
                for j in range(int(r.integers(5,11))):
                    a+=r.uniform(-.55,.55);q=p+np.array([np.cos(a),np.sin(a)])*r.uniform(12,30);cv2.line(L,tuple(np.int32(p)),tuple(np.int32(q)),255,max(1,int(w)),cv2.LINE_AA)
                    if r.random()<.35: b=a+r.choice([-1,1])*r.uniform(.6,1.1);cv2.line(L,tuple(np.int32(q)),tuple(np.int32(q+np.array([np.cos(b),np.sin(b)])*r.uniform(10,26))),255,max(1,int(w*.6)),cv2.LINE_AA)
                    p=q;w*=.85
        c=(L.astype(np.float32)/255)[:,:,None]*.85;new=new*(1-c)+np.array([22,16,16])*c
    rgb=rgb*(1-m)+new*m
    for (x,y,R) in eyes:
        d=np.hypot(np.arange(im.shape[1])[None]-x*k,yy-y*k);a=np.clip((R*.5*k-d)/3,0,1)[:,:,None];v=np.percentile(rgb[int((y-R*.7)*k):int((y+R*.7)*k),int((x-R*.7)*k):int((x+R*.7)*k)].mean(2),75);rgb=rgb*(1-a)+np.array([v*1.0,v*1.0,v*.97])*a
    o=np.dstack([rgb.clip(0,255).astype(np.uint8),im[:,:,3]])
    if align:
        s,d=[np.float32(z)*k for z in align];M,_=cv2.estimateAffinePartial2D(s,d);o=cv2.warpAffine(o,M,(o.shape[1],o.shape[0]),borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f'{B}/cut/{out}.png',o)
if __name__=='__main__' and 'dev' in sys.argv: ash('dev_ghost',[(270,190,15),(360,188,15)],'dev_ash',align=([(270,190),(360,188)],[(268,180),(353,175)]),skinlo=330)
