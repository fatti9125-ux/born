import cv2,numpy as np
# door strip is static: replace it by the clean first drawing, matched in brightness
x0,x1,y0,y1=1395,1700,520,800;r=cv2.imread('big/chair/000.jpg').astype(np.float32)
m=np.zeros(r.shape[:2],np.float32);m[y0+20:y1-10,x0+20:x1-20]=1;m=cv2.GaussianBlur(m,(0,0),8)[:,:,None]
for f in range(1,81):
    p=f'big/chair/{f:03d}.jpg';i=cv2.imread(p).astype(np.float32);a=i[y0:y1,x0:x1].reshape(-1,3);b=r[y0:y1,x0:x1].reshape(-1,3);g=np.median(a,0)-np.median(b,0);i=i*(1-m)+(r+g)*m;cv2.imwrite(p,i.clip(0,255).astype(np.uint8),[1,96])
