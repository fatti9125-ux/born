import json,cv2,os,numpy as np
def px(n,x,y):
    im=cv2.imread(f'img/{n}.png');return [int(z) for z in np.median(im[max(0,y-2):y+3,max(0,x-2):x+3].reshape(-1,3),0)[::-1]]
R={}
def rig(n,head,face,chest,eyes=(),brows=(),mouth=None,hand=None,wave=()):
    if not os.path.exists(f'img/{n}.png'): return
    r=dict(head=head,face=face,chest=chest,brows=[list(b) for b in brows],wave=[list(w) for w in wave],eyes=[dict(c=e[0],w=e[1],h=e[2],a=e[3],skin=px(n,*e[4]),lash=e[5] if len(e)>5 else 5) for e in eyes])
    if mouth: c,w,sk,lp=mouth[:4];r['mouth']=dict(c=c,w=w,skin=px(n,*sk),lip=px(n,*lp),**(mouth[4] if len(mouth)>4 else {}))
    if hand: r['hand']=list(hand)
    R[n]=r
exec(open('rigs.py').read());json.dump(R,open('rig.json','w'));print(list(R))
