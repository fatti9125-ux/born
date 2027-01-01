# builds the phone close-up pieces: cu_phone.png (4480x1920, clean keypad), cu_finger.png (RGBA) 
import cv2,numpy as np,openvino as ov,sys
from PIL import Image,ImageDraw,ImageFont
A='../anim/';c=ov.Core();m=c.read_model(A+'ref/av3.onnx');m=c.compile_model(m,'CPU',{'INFERENCE_PRECISION_HINT':'bf16'})
up=lambda i:(m((i[None].transpose(0,3,1,2)[:,::-1]/255.).astype(np.float32))[0][0][::-1].transpose(1,2,0).clip(0,1)*255).round().astype(np.uint8)
p=up(cv2.imread(A+'art/k_hold.png'));K=4
im=Image.fromarray(p[:,:,::-1].copy());S=2;w0,y0,x1,y1=482,233,650,402
L=Image.new('RGB',((x1-w0)*K*S,(y1-y0)*K*S),(38,38,42));d=ImageDraw.Draw(L);f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(s*K*S))
Y=[250,282,311,340,369];X=[513,566,619]
q=lambda x,y:((x-w0)*K*S,(y-y0)*K*S)
def keyb(x,y,w,h,fill=(66,66,72)):
    a,b=q(x-w/2,y-h/2),q(x+w/2,y+h/2);d.rounded_rectangle([*a,*b],6*K*S,fill=fill,outline=(8,8,10),width=int(1.5*K*S));d.rounded_rectangle([a[0]+3*K*S,a[1]+2.2*K*S,b[0]-3*K*S,a[1]+4.6*K*S],K*S,fill=tuple(min(255,v+34) for v in fill))
T=[('1','.'),('2','abc'),('3','def'),('4','ghi'),('5','jkl'),('6','mno'),('7','pqrs'),('8','tuv'),('9','wxyz'),('*','+'),('0','_'),('#','')]
def phone_ic(x,y,col,down):
    a=Image.new('L',(40*K*S,40*K*S),0);e=ImageDraw.Draw(a);s=K*S;e.arc([8*s,10*s,32*s,34*s],200,340,fill=255,width=int(4.6*s));e.rounded_rectangle([6.5*s,15.5*s,13.5*s,21*s],int(1.5*s),fill=255);e.rounded_rectangle([26.5*s,15.5*s,33.5*s,21*s],int(1.5*s),fill=255);a=a.resize((int(25*s),)*2,Image.LANCZOS).rotate(0 if down else 130,Image.BICUBIC);u=q(x,y);L.paste(Image.new('RGB',a.size,col),(int(u[0]-a.size[0]/2),int(u[1]-a.size[1]/2)+(0 if down else 0)),a)
keyb(X[0],Y[0],46,25);phone_ic(X[0],Y[0],(70,210,90),0);keyb(X[2],Y[0],46,25);phone_ic(X[2],Y[0],(230,60,50),1);keyb(X[1],Y[0],38,27,(54,54,60));d.rounded_rectangle([*q(X[1]-9,Y[0]-7),*q(X[1]+9,Y[0]+7)],4*K*S,outline=(150,150,160),width=int(1.5*K*S))
for i,(a,b) in enumerate(T):
    x,y=X[i%3],Y[1+i//3];keyb(x,y,46,25);d.text(q(x-9 if b else x,y+.8),a,font=f(15),fill=(238,240,244),anchor='mm');b and d.text(q(x+10,y+1.5),b,font=f(7),fill=(170,174,184),anchor='mm')
L=L.resize(((x1-w0)*K,(y1-y0)*K),Image.LANCZOS);mk=Image.new('L',L.size,0);ImageDraw.Draw(mk).rounded_rectangle([0,0,L.size[0]-1,L.size[1]-1],9*K,fill=255);im.paste(L,(w0*K,y0*K),mk);cv2.imwrite(A+'cu_phone.png',np.asarray(im)[:,:,::-1])
h=up(cv2.imread(A+'art/k_finger.png')).astype(np.float32);b_,g,r=h[:,:,0],h[:,:,1],h[:,:,2];ex=g-np.maximum(r,b_);a=1-np.clip((ex-6)/26,0,1)
n,lb,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));k=1+np.argmax(st[1:,4]);a=a*cv2.dilate((lb==k).astype(np.uint8),np.ones((9,9)));a=cv2.erode(a.astype(np.float32),np.ones((5,5)));a=cv2.GaussianBlur(a,(0,0),1.3)
g2=np.minimum(g,np.maximum(r,b_)+2);o=np.dstack([b_,g2,r,a*255]).clip(0,255).astype(np.uint8);cv2.imwrite(A+'cu_finger.png',o)
v=cv2.imread(A+'cu_phone.png')[:,1400:3200];bgc=np.full_like(o[:,:,:3],(90,60,60));t=(bgc*(1-a[:,:,None])+o[:,:,:3]*a[:,:,None])[:,1400:];cv2.imwrite(A+'v.jpg',np.concatenate([cv2.resize(v,(900,960)),cv2.resize(t.astype(np.uint8),(1000,624)).repeat(1,0) if 0 else cv2.copyMakeBorder(cv2.resize(t.astype(np.uint8),(1000,624)),0,336,0,0,0)],1))
