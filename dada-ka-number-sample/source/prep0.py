import sys,cv2,numpy as np,onnxruntime as ort,os
so=ort.SessionOptions();so.enable_cpu_mem_arena=False;so.intra_op_num_threads=2;seg=None
for n in sys.argv[1:]:
    im=cv2.imread(f'img/{n}.png');po=im.shape[1]<800;u=cv2.resize(im,None,fx=2.5 if po else 2.2,fy=2.5 if po else 2.2,interpolation=cv2.INTER_LANCZOS4)
    if not os.path.exists(f'up/{n}.png'): cv2.imwrite(f'up/{n}.png',u)
    if po:
        seg=seg or ort.InferenceSession('isnet-anime.onnx',so);h,w=im.shape[:2];s=1024/max(h,w);z=cv2.resize(im,(int(w*s),int(h*s)));p=np.zeros((1024,1024,3),np.float32);p[:z.shape[0],:z.shape[1]]=z[:,:,::-1]/255
        a=seg.run(None,{seg.get_inputs()[0].name:p.transpose(2,0,1)[None]})[0][0,0][:z.shape[0],:z.shape[1]];np.save(f'cut/{n}.a.npy',(a*255).astype(np.uint8))
        a=cv2.resize(a,(u.shape[1],u.shape[0]),interpolation=cv2.INTER_CUBIC);a=np.clip((cv2.GaussianBlur(a,(0,0),1.5)-.45)/.25,0,1);k=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));a*=cv2.dilate((k[1]==1+np.argmax(k[2][1:,4])).astype(np.float32),np.ones((9,9)))
        cv2.imwrite(f'cut/{n}.png',np.dstack([cv2.imread(f'up/{n}.png'),(a*255).astype(np.uint8)]))
    print(n)
