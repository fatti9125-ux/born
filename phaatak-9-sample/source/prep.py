# upscale + cut out: prep.py BASE names...
import sys,numpy as np,cv2,onnxruntime as ort,openvino as ov,os
B=sys.argv[1]
c=ov.Core();sr=c.compile_model(B+'/esr/RealESRGAN_x4plus_256_int4.xml','CPU')
def up(im,scale):
    h,w=im.shape[:2];P=16;T=256-2*P;x=cv2.copyMakeBorder(im,P,P+T,P,P+T,cv2.BORDER_REFLECT_101)[:,:,::-1].astype(np.float32)/255
    o=np.zeros((h+T,w+T,3),np.float32);o=np.zeros(((h//T+1)*T*4,(w//T+1)*T*4,3),np.float32)
    for a in range(0,h,T):
        for b in range(0,w,T):
            r=sr(x[a:a+256,b:b+256].transpose(2,0,1)[None])[0][0].transpose(1,2,0);o[a*4:(a+T)*4,b*4:(b+T)*4]=r[P*4:-P*4,P*4:-P*4]
    o=(o[:h*4,:w*4].clip(0,1)*255)[:,:,::-1];return cv2.resize(o,None,fx=scale/4,fy=scale/4,interpolation=cv2.INTER_AREA).round().astype(np.uint8)
seg=None
for n in sys.argv[2:]:
    im=cv2.imread(f'{B}/img/{n}.png');port=im.shape[1]<800
    u=up(im,2.5 if port else 2.2);cv2.imwrite(f'{B}/up/{n}.png',u)
    if port:
        seg=seg or ort.InferenceSession(B+'/isnet-anime.onnx')
        h,w=im.shape[:2];s=1024/max(h,w);z=cv2.resize(im,(int(w*s),int(h*s)));p=np.zeros((1024,1024,3),np.float32);p[:z.shape[0],:z.shape[1]]=z[:,:,::-1]/255
        a=seg.run(None,{seg.get_inputs()[0].name:p.transpose(2,0,1)[None]})[0][0,0][:z.shape[0],:z.shape[1]]
        a=cv2.resize(a,(u.shape[1],u.shape[0]),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),1.5);a=np.clip((a-.45)/.25,0,1)
        k=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));big=1+np.argmax(k[2][1:,4]);a*=cv2.dilate((k[1]==big).astype(np.float32),np.ones((9,9)))
        cv2.imwrite(f'{B}/cut/{n}.png',np.dstack([u,(a*255).astype(np.uint8)]))
    print(n,u.shape,flush=True)
