import cv2,numpy as np,openvino as ov
c=ov.Core();m=c.read_model('ref/av3.onnx')
def up(i):
    m.reshape([1,3,*i.shape[:2]]);n=c.compile_model(m,'CPU');return (n((i[None].transpose(0,3,1,2)[:,::-1]/255.).astype(np.float32))[0][0][::-1].transpose(1,2,0).clip(0,1)*255).round().astype(np.uint8)
def crop(s,o,x,y,w):
    h=round(w*480/1120);i=cv2.imread(f'art/{s}.png')[y:y+h,x:x+w];cv2.imwrite(f'art/{o}.png',cv2.resize(up(i),(1120,480),interpolation=cv2.INTER_AREA))
crop('k_lift_b','k_suno',320,14,610);crop('k_lift_b','k_khaana4',405,18,430)
# Dada's own portrait (from the one master drawing) in black and white inside the frame
i=cv2.imread('art/k_photo2.png');d=up(cv2.imread('art/M_dada.png')[0:440,165:555]);g=cv2.cvtColor(d,cv2.COLOR_BGR2GRAY).astype(np.float32);hs=cv2.cvtColor(d,cv2.COLOR_BGR2HSV)
Q=np.float32([[1472-900,35],[1690-900,17],[1690-900,286],[1472-900,264]])*1120/900
H,W_=g.shape;M=cv2.getPerspectiveTransform(np.float32([[0,0],[W_,0],[W_,H],[0,H]]),Q);p=cv2.warpPerspective(cv2.GaussianBlur(g,(0,0),2.2),M,(1120,480),flags=cv2.INTER_AREA)
hv=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);grey=(~((hv[:,:,1]>120)&(hv[:,:,0]<22)|(i.mean(2)<42))).astype(np.uint8);poly=np.zeros((480,1120),np.uint8);cv2.fillConvexPoly(poly,np.int32(Q+np.float32([[-3,-3],[3,-3],[3,3],[-3,3]])),1);k=cv2.morphologyEx(grey*poly,cv2.MORPH_CLOSE,np.ones((5,5)))
k=cv2.GaussianBlur(k.astype(np.float32),(0,0),.7)[:,:,None];sh=i.mean(2)/np.median(i.mean(2)[k[:,:,0]>.9]);n=(p*.80*sh)[:,:,None]*np.array([.92,.98,1.04]);i=(i*(1-k)+n*k).clip(0,255).astype(np.uint8);cv2.imwrite('art/k_photo3.png',i)
