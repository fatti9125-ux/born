# cut one person out of a wide scene: isnet on a crop, pasted back to a full-size RGBA
import sys,cv2,numpy as np,onnxruntime as ort
n,out=sys.argv[1:3];x0,y0,x1,y1=map(int,sys.argv[3:7]);so=ort.SessionOptions();so.enable_cpu_mem_arena=False;so.intra_op_num_threads=2;seg=ort.InferenceSession('isnet-anime.onnx',so)
im=cv2.imread(f'img/{n}.png');c=im[y0:y1,x0:x1];h,w=c.shape[:2];s=1024/max(h,w);z=cv2.resize(c,(int(w*s),int(h*s)));p=np.zeros((1024,1024,3),np.float32);p[:z.shape[0],:z.shape[1]]=z[:,:,::-1]/255
a=seg.run(None,{seg.get_inputs()[0].name:p.transpose(2,0,1)[None]})[0][0,0][:z.shape[0],:z.shape[1]];A=np.zeros(im.shape[:2],np.float32);A[y0:y1,x0:x1]=cv2.resize(a,(w,h))
u=cv2.imread(f'up/{n}.png');A=cv2.resize(A,(u.shape[1],u.shape[0]),interpolation=cv2.INTER_CUBIC);A=np.clip((cv2.GaussianBlur(A,(0,0),1.2)-.4)/.3,0,1);cv2.imwrite(f'cut/{out}.png',np.dstack([u,(A*255).astype(np.uint8)]))
g=np.full_like(u,(60,140,60));cv2.imwrite('v.jpg',cv2.resize((u*A[:,:,None]+g*(1-A[:,:,None])).astype(np.uint8)[:,int(x0*2.2):int(x1*2.2)],None,fx=.8,fy=.8))
