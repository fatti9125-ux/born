import sys,cv2,numpy as np,glob
# black-background shots: remove only tiny loose specks (small and far from the figure's big shapes)
for n in sys.argv[1:]:
    for p in sorted(glob.glob(f'big/{n}/*.jpg')):
        i=cv2.imread(p);m=(i.max(2)>22).astype(np.uint8);c,l,s,_=cv2.connectedComponentsWithStats(m);g=np.isin(l,1+np.nonzero(s[1:,4]>2500)[0]).astype(np.uint8)
        k=cv2.morphologyEx(cv2.copyMakeBorder(g,60,60,60,60,cv2.BORDER_REPLICATE),cv2.MORPH_CLOSE,np.ones((31,31),np.uint8))[60:-60,60:-60];k=cv2.GaussianBlur(cv2.dilate(k,np.ones((13,13),np.uint8)).astype(np.float32),(0,0),2)[:,:,None];cv2.imwrite(p,(i*k).astype(np.uint8),[1,96])
