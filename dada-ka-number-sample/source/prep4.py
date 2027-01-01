import cv2,numpy as np,openvino as ov
c=ov.Core();m=c.read_model('ref/av3.onnx')
def up(i):
    m.reshape([1,3,*i.shape[:2]]);n=c.compile_model(m,'CPU');return (n((i[None].transpose(0,3,1,2)[:,::-1]/255.).astype(np.float32))[0][0][::-1].transpose(1,2,0).clip(0,1)*255).round().astype(np.uint8)
def crop(s,o,x,y,w):
    h=round(w*480/1120);i=cv2.imread(f'art/{s}.png')[y:y+h,x:x+w];cv2.imwrite(f'art/{o}.png',cv2.resize(up(i),(1120,480),interpolation=cv2.INTER_AREA))
crop('k_talk5','k_talk6',300,14,640)
