# swap.py art-name x0 y0 x1 y1  cx cy width [shear] : remove desk phone in box, lay the small mobile there
import sys,cv2,numpy as np
n=sys.argv[1];x0,y0,x1,y1,cx,cy=map(int,sys.argv[2:8]);wd=float(sys.argv[8]);sq=float(sys.argv[9]) if len(sys.argv)>9 else .62
i=cv2.imread(f'art/{n}.png');
import os
if os.path.exists(f'art/{n}_0.png'): i=cv2.imread(f'art/{n}_0.png')
else: cv2.imwrite(f'art/{n}_0.png',i)
m=np.zeros(i.shape[:2],np.uint8);cv2.rectangle(m,(x0,y0),(x1,y1),255,-1);i=cv2.inpaint(i,m,5,cv2.INPAINT_TELEA)
o=cv2.imread('lyphone.png',-1).astype(np.float32);o[:,:,:3]=(o[:,:,:3]*1.5+14).clip(0,255);a=o[:,:,3:]/255;o=np.dstack([o[:,:,:3]*a,a*255]);h=int(wd*o.shape[0]/o.shape[1]*sq/.62);o=cv2.resize(o,(int(wd),h),interpolation=cv2.INTER_AREA);o=cv2.copyMakeBorder(o,3,3,3,3,0);a=o[:,:,3]/255;ring=cv2.dilate(a,np.ones((3,3)));Y,X=cy-o.shape[0]//2,cx-o.shape[1]//2;R=i[Y:Y+o.shape[0],X:X+o.shape[1]].astype(np.float32);R=R*(1-ring[:,:,None])+o[:,:,:3];i[Y:Y+o.shape[0],X:X+o.shape[1]]=R.clip(0,255);cv2.imwrite(f'art/{n}.png',i);c=i[max(0,cy-120):cy+120,max(0,cx-220):cx+220];cv2.imwrite('v.jpg',cv2.resize(c,None,fx=2,fy=2))
