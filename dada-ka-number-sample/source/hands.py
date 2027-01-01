import cv2,numpy as np
K=4;up=lambda n:cv2.resize(cv2.imread(n),None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);ink=(18,18,14)
def spline(P,n=24):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(P[-1]);return np.array(o)
def line(im,P,w,c=ink): cv2.polylines(im,[np.int32(spline(P)*K)],False,c,int(w*K),cv2.LINE_AA)
def poly(shape,P): m=np.zeros(shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(P*K)],255,cv2.LINE_AA);return m[:,:,None]/255.
# FOUR: take the open palm, tuck the thumb away behind it
im=up('count4_raw.png');bg=np.median(im[:60*K,:30*K].reshape(-1,3),0)
edge=[(161.5,205),(157,228),(149,250),(140,272),(131,294),(123.5,316),(122,334),(127,352),(136,369)]
e=spline(edge);P=np.vstack([e,[(120,372),(95,340),(60,330),(30,250),(30,160),(110,150),(158,190),(161,200)]]);m=poly(im.shape,P);noise=np.random.default_rng(0).normal(0,2,im.shape);im=(im*(1-m)+(bg+noise)*m).clip(0,255).astype(np.uint8)
sk=np.median(im[300*K:330*K,160*K:190*K].reshape(-1,3),0);cv2.fillPoly(im,[np.int32(np.array([(140,275),(152,256),(158,262),(150,285),(143,300),(134,300)])*K)],[int(v) for v in sk],cv2.LINE_AA)
line(im,edge,3.2);cv2.imwrite('img/count4.png',cv2.resize(im,None,fx=1/K,fy=1/K,interpolation=cv2.INTER_AREA))
# THREE: raise a ring finger on the 'two' hand, little finger stays folded
im=up('img/count2.png').astype(np.float32);sk=np.median(im[200*K:212*K,262*K:285*K].reshape(-1,3),0);sd=np.median(im[105*K:150*K,316*K:322*K].reshape(-1,3),0)
pal=spline([(299,226),(312,214),(338,212),(352,222),(336,240),(322,257),(309,275),(299,281),(284,277),(278,262),(290,254),(298,240)]);m=poly(im.shape,pal);im=im*(1-m)+sk*m
s=poly(im.shape,spline([(296,246),(300,250),(293,262),(282,268),(284,277),(300,280),(309,274),(313,266),(303,262),(304,250)]));im=im*(1-s)+sd*s
fing=spline([(252,189),(262,172),(280,118),(300,62),(314,39),(333,32),(352,42),(357.5,64),(350,95),(336,135),(318,178),(305,199),(300,206),(276,204),(262,198)]);M=cv2.getRotationMatrix2D((285*K,196*K),-17,.93);M[:,2]+=np.array([38,27])*K
f=cv2.warpAffine(im.astype(np.uint8),M,(im.shape[1],im.shape[0]),flags=cv2.INTER_CUBIC);fm=cv2.warpAffine((poly(im.shape,fing)*255).astype(np.uint8),M,(im.shape[1],im.shape[0]))[:,:,None]/255.
src=up('img/count2.png').astype(np.float32);f=cv2.warpAffine(src.astype(np.uint8),M,(im.shape[1],im.shape[0]),flags=cv2.INTER_CUBIC);im=im*(1-fm)+f*fm
tm=poly(im.shape,spline([(258,214),(284,213),(296,219),(299.5,230),(295,244),(284,256),(262,262),(240,262),(232,230)]));im=im*(1-tm)+src*tm   # thumb back in front
im=im.clip(0,255).astype(np.uint8);cv2.imwrite('img/count3.png',cv2.resize(im,None,fx=1/K,fy=1/K,interpolation=cv2.INTER_AREA))
cv2.imwrite('v.jpg',np.concatenate([cv2.resize(cv2.imread(f'img/count{n}.png'),(700,700)) for n in(3,4)],1))
