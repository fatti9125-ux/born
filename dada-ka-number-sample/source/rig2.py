# rig2.py : puppet-warp character engine. All rig numbers are in original picture pixels.
import sys,json,math,os,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
B=os.environ.get('FB','.');W,H,PH=1920,1080,818;Y0=(H-PH)//2;FPS=30
TL=json.load(open(B+'/tl.json'));RIG=json.load(open(B+'/rig.json')) if os.path.exists(B+'/rig.json') else {}
SP=TL['spans'];EV=TL['ev'];EN=TL['e'];CE=TL['c']
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
lin=lambda x,a,b:min(1,max(0,(x-a)/(b-a)))
ov_=lambda x:1+2.2*(min(1,max(0,x))-1)**3+1.2*(min(1,max(0,x))-1)**2     # ease-out with a little overshoot
def key(t,*ks):
    """keyframes ((time,value),...) with smooth easing"""
    if t<=ks[0][0]: return ks[0][1]
    for (a,u),(b,v) in zip(ks[:-1],ks[1:]):
        if t<b: return u+(v-u)*ease((t-a)/(b-a))
    return ks[-1][1]
def hx(s): return np.array([int(s[i:i+2],16) for i in(5,3,1)],np.float32)/255
yy,xx=np.mgrid[0:PH,0:W].astype(np.float32);q_=4;qy,qx=np.mgrid[0:PH//q_+2,0:W//q_+2].astype(np.float32)*q_
MS={1:(.62,.30,0),2:(.86,.62,1),3:(1.12,.52,1),4:(.50,.62,0),5:(1.0,.26,2),6:(.95,.95,1)}
@functools.lru_cache(24)
def sprite(n,m=0,e=0,cutout=True):
    k=2.5 if cutout else 2.2
    im=cv2.imread(f'{B}/cut/{n}.png',-1) if cutout else cv2.imread(f'{B}/up/{n}.png');r=RIG.get(n,{});rgb=im[:,:,:3].astype(np.float32);S=4
    def patch(box,fn):
        x0,y0,x1,y1=[max(0,int(v)) for v in box];x1=min(x1,rgb.shape[1]);y1=min(y1,rgb.shape[0]);p=Image.fromarray(rgb[y0:y1,x0:x1,::-1].clip(0,255).astype(np.uint8)).resize(((x1-x0)*S,(y1-y0)*S),Image.BICUBIC);d=ImageDraw.Draw(p);fn(d,lambda P:[((x-x0)*S,(y-y0)*S) for x,y in P],p);rgb[y0:y1,x0:x1]=np.asarray(p.resize((x1-x0,y1-y0),Image.LANCZOS))[:,:,::-1]
    rot=lambda P,c,an:[(c[0]+(x*math.cos(an)-y*math.sin(an)),c[1]+(x*math.sin(an)+y*math.cos(an))) for x,y in P]
    if m and 'mouth' in r:
        q=r['mouth'];c=(q['c'][0]*k,q['c'][1]*k);w=q['w']*k;an=math.radians(q.get('a',0));mw,mo,te=MS[m];mw*=w;mo*=w*q.get('open',1);th=[math.pi*i/36 for i in range(37)];skin=tuple(q['skin']);lip=tuple(q['lip']);ink=(16,9,9)
        U=[(-mw*math.cos(t),-mo*.34*math.sin(t)**.8+.05*w*math.exp(-(math.cos(t)/.16)**2)) for t in th];D_=[(mw*math.cos(t),mo*.72*math.sin(t)**.75) for t in th]
        if m==4: U=[(-mw*math.cos(t),-mo*.55*math.sin(t)) for t in th];D_=[(mw*math.cos(t),mo*.6*math.sin(t)) for t in th]
        lw=q.get('lw',.1);fat=[(x*1.1,y*1.1+(lw*w if y>0 else -.8*lw*w)*abs(math.sin(math.acos(max(-1,min(1,x/mw)))))) for x,y in U+D_]
        def fn(d,L,p):
            if q.get('cw',1.2): 
                cv=Image.new('L',p.size,0);ImageDraw.Draw(cv).polygon(L(rot([(q.get('cw',1.2)*w*math.cos(t),q.get('ch',.5)*w*math.sin(t)+q.get('cy',0)*w) for t in np.linspace(0,2*math.pi,60)],c,an)),fill=255)
                cv=cv.resize((p.size[0]//8,p.size[1]//8)).resize(p.size,Image.BICUBIC);p.paste(Image.new('RGB',p.size,skin),(0,0),cv)
            fp=L(rot(fat,c,an));d.polygon(fp,fill=lip);d.line(fp+[fp[0]],fill=tuple(int(v*.5) for v in lip),width=int(1.6*S),joint='curve')
            pts=L(rot(U+D_,c,an));d.polygon(pts,fill=(40,12,15));mk=Image.new('L',p.size,0);ImageDraw.Draw(mk).polygon(pts,fill=255);q2=p.copy();dd=ImageDraw.Draw(q2)
            if te:
                yb=-mo*.02 if te==1 else mo*.8;dd.polygon(L(rot([(-mw,-mo),(mw,-mo),(mw*.9,yb+mo*.10),(0,yb+mo*.18),(-mw*.9,yb+mo*.10)],c,an)),fill=tuple(q.get('teeth',(205,198,184))))
                if te==2: dd.line(L(rot([(-mw,mo*.2),(mw,mo*.2)],c,an)),fill=(60,30,30),width=int(1.6*S))
            if m in(2,3,6): dd.ellipse([*L(rot([(-mw*.55,mo*.38)],c,0))[0],*L(rot([(mw*.55,mo*1.3)],c,0))[0]],fill=(132,54,52))
            p.paste(q2,(0,0),mk);d.line(pts+[pts[0]],fill=ink,width=int(3*S),joint='curve')
        R=w*2.1;patch((c[0]-R,c[1]-R*.9,c[0]+R,c[1]+R*1.1),fn)
    if e:
        for q in r.get('eyes',[]):
            c=(q['c'][0]*k,q['c'][1]*k);w,h=q['w']*k,q['h']*k;an=math.radians(q.get('a',0));sk=tuple(q['skin'])
            def fn(d,L,p):
                E=[(w*1.06*math.cos(t),h*1.14*math.sin(t)) for t in np.linspace(0,2*math.pi,60)];lw=int(q.get('lash',5)*S)
                if e==1: yb=.05*h;d.polygon(L(rot([(x,min(y,yb)) for x,y in E],c,an)),fill=sk);d.line(L(rot([(-w*1.05,yb*.8),(-w*.5,yb),(0,yb*1.1),(w*.5,yb),(w*1.05,yb*.8)],c,an)),fill=(14,8,8),width=lw,joint='curve')
                else: d.polygon(L(rot(E,c,an)),fill=sk);d.line(L(rot([(w*1.05*math.cos(t),h*.75*math.sin(t)) for t in np.linspace(.05,math.pi-.05,30)],c,an)),fill=(14,8,8),width=lw,joint='curve')
            patch((c[0]-w*1.5,c[1]-w*1.3,c[0]+w*1.5,c[1]+w*1.3),fn)
    if not cutout: return rgb.clip(0,255).astype(np.uint8)
    a=im[:,:,3];P_=14;a=np.pad(a,((0,0),(P_,P_)));a[:,:P_]=0;ring=cv2.GaussianBlur(cv2.dilate(im[:,:,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(10,10))),(0,0),1.0)
    return np.dstack([rgb*(im[:,:,3:]/255.),np.maximum(ring,im[:,:,3]).astype(np.float32)]).clip(0,255).astype(np.uint8)
def field(u,v,ops):
    """sum of soft displacements, evaluated at picture coordinates u,v (coarse grid)"""
    du=np.zeros_like(u);dv=np.zeros_like(v)
    for o in ops:
        k=o[0]
        if k=='head':      # pivot, y1 (fully head above), y2 (body below), rot deg, dx, dy
            _,px,py,y1,y2,a,dx,dy=o[:8];m=np.clip((y2-v)/(y2-y1),0,1);m=m*m*(3-2*m)
            if len(o)>8: m=m*np.clip((u-o[8])/o[10],0,1)*np.clip((o[9]-u)/o[10],0,1)   # only between x0..x1: the room stays still
            r=math.radians(a);du+=m*(-(v-py)*r+dx);dv+=m*((u-px)*r+dy)
        elif k=='turn':    # face ellipse: features slide further than the outline = a small 3D head turn
            _,cx,cy,rx,ry,dx,dy=o;r2=((u-cx)/rx)**2+((v-cy)/ry)**2;m=np.clip(1-r2,0,1);du+=m*dx;dv+=m*dy
        elif k=='loc':     # soft local push
            _,cx,cy,rx,ry,dx,dy=o;m=np.exp(-((u-cx)/rx)**2-((v-cy)/ry)**2);du+=m*dx;dv+=m*dy
        elif k=='box':     # solid region with soft edge: hands, arms, props
            _,x0,y0,x1,y1,f,dx,dy=o;g=lambda z,a,b:np.clip((z-a)/f+.5,0,1)*np.clip((b-z)/f+.5,0,1);m=g(u,x0,x1)*g(v,y0,y1);m=m*m*(3-2*m);du+=m*dx;dv+=m*dy
        elif k=='rot':     # rotate a soft ellipse about a joint
            _,px,py,cx,cy,rx,ry,a=o;r2=((u-cx)/rx)**2+((v-cy)/ry)**2;m=np.clip(1.6-r2*1.6,0,1);m=m*m*(3-2*m);r=math.radians(a);du+=m*-(v-py)*r;dv+=m*(u-px)*r
        elif k=='breath':  # chest swells
            _,cx,cy,rx,ry,a=o;m=np.exp(-((u-cx)/rx)**2-((v-cy)/ry)**2);du+=m*(u-cx)/rx*a*.8;dv+=-m*a
        elif k=='wave':    # cloth / hair drift
            _,cx,cy,rx,ry,a,ph=o;m=np.exp(-((u-cx)/rx)**2-((v-cy)/ry)**2);du+=m*a*np.sin(v*.03+ph)
    return du,dv
def _map(ax,ay,X,Y,s,rot,ops,k):
    """screen grid -> picture coords with picture point (ax,ay) placed at screen (X,Y); s = screen px per picture px"""
    r=math.radians(-rot);a,b=(qx-X)/s,(qy-Y)/s;u=a*math.cos(r)-b*math.sin(r)+ax;v=a*math.sin(r)+b*math.cos(r)+ay
    if ops: du,dv=field(u,v,ops);u=u-du;v=v-dv
    f=lambda z:cv2.warpAffine(z*k,np.float32([[q_,0,0],[0,q_,0]]),(W,PH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return f(u),f(v)
def put(fr,sp,ax,ay,X,Y,s,rot=0,ops=(),tint=(1,1,1),bright=1,alpha=1,k=2.5):
    mx,my=_map(ax,ay,X,Y,s,rot,ops,k);o=cv2.remap(sp,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0).astype(np.float32)/255;a=o[:,:,3:]*alpha
    return fr*(1-a)+o[:,:,:3]*alpha*np.array(tint,np.float32)*bright
def scene(n,z=1,cx=.5,cy=.5,rot=0,dx=0,dy=0,ops=(),im=None,blur=0):
    im=bg(n,blur) if im is None else im;h,w=im.shape[0]/2.2,im.shape[1]/2.2;s=max(W/w,PH/h)*z;hw,hh=W/2/s,PH/2/s;pad=(abs(dx)+abs(dy))/s;X=min(max(cx*w,hw+pad),w-hw-pad) if z>1.0 else w/2;Y=min(max(cy*h,hh),h-hh)
    mx,my=_map(X,Y,W/2+dx,PH/2+dy,s,rot,ops,2.2);return cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)/255
def pos(n,pt,z,cx,cy,dx=0,dy=0,rot=0):
    im=bg(n);h,w=im.shape[0]/2.2,im.shape[1]/2.2;s=max(W/w,PH/h)*z;hw,hh=W/2/s,PH/2/s;X=min(max(cx*w,hw),w-hw);Y=min(max(cy*h,hh),h-hh);a,b=(pt[0]-X)*s,(pt[1]-Y)*s;r=math.radians(rot);return a*math.cos(r)-b*math.sin(r)+W/2+dx,a*math.sin(r)+b*math.cos(r)+PH/2+dy,s
@functools.lru_cache(40)
def bg(n,blur=0):
    im=cv2.imread(f'{B}/up/{n}.png');return cv2.GaussianBlur(im,(0,0),blur) if blur else im
def talk(k,f,fake=False):
    if fake:
        g=f//3;r=np.random.default_rng(g*7+11).random();ph=math.sin(f*.11)+math.sin(f*.047+1);return 0 if ph<-.55 else (1,2,5,1,4,3,2,0)[int(r*8)]
    a,b=SP[k]
    if not a<=f/FPS<b: return 0
    i=f-f%3;e=np.mean(EN[i:i+3]);c=np.mean(CE[i:i+3])
    if e<.14: return 0
    if e<.42: return 1 if c<1500 else 5
    if c<900: return 4
    if c>2100: return 5 if e<.8 else 3
    return 6 if e>1.5 else 2
def blink(i,at):
    for a in at:
        if 0<=i-a<9: return (1,1,1,2,2,2,1,1,1)[i-a]
    return 0
n1=lambda t,p=0:.55*math.sin(t*1.13+p)+.3*math.sin(t*2.07+p*2.3)+.15*math.sin(t*3.4+p*.7)
def life(n,t,m=0,turn=(0,0),nod=0,tilt=0,gaze=(0,0),brow=0,br=1,p=0,hand=(0,0),amp=1,tremble=0):
    """everything that moves on one character this frame"""
    r=RIG[n];hd=r['head'];f=r['face'];o=[];tr=tremble*math.sin(t*61)*.9;j=(m in(2,3,6))*1.0
    o.append(('head',*hd,amp*(1.1*n1(t,p)+tilt),turn[0]*.45+amp*1.2*n1(t*.8,p+2)+tr,nod+amp*.8*n1(t*1.3,p+4)+j*.9))
    o.append(('turn',*f,turn[0]+amp*1.5*n1(t*.7,p+1),turn[1]+amp*.8*n1(t*.9,p+3)))
    c=r['chest'];o.append(('breath',*c,br*2.6*math.sin(t*1.9+p)))
    for q in r.get('eyes',[]): o.append(('loc',q['c'][0],q['c'][1],q['w']*.62,q['h']*.8,gaze[0],gaze[1]))
    for q in r.get('brows',[]): o.append(('loc',q[0],q[1],q[2],q[3],0,-brow+(-1.0*j)))
    if 'mouth' in r and m: q=r['mouth'];o.append(('loc',q['c'][0],q['c'][1]+q['w']*1.1,q['w']*1.6,q['w']*.9,0,{2:2.2,3:1.8,4:2.0,6:4.0}.get(m,.5)))
    if 'hand' in r: o.append(('box',*r['hand'],hand[0]+tr,hand[1]+.9*math.sin(t*1.9+p-.6)+tr))
    for w in r.get('wave',[]): o.append(('wave',*w,t*1.6))
    return o
def actor(fr,n,t,X,Y,s,m=0,e=0,rot=0,tint=(1,1,1),bright=1,alpha=1,mix=None,**kw):
    r=RIG[n];sp=sprite(n,m,e)
    if mix: sp=cv2.addWeighted(sp,1-mix[1],sprite(mix[0],0,e),mix[1],0)
    return put(fr,sp,r['face'][0],r['face'][1],X,Y,s*2.5,rot,life(n,t,m,**kw),tint,bright,alpha)
# ---------- atmosphere ----------
def _noise(seed,w=2880,h=PH):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32)
    for g,a in((5,1),(10,.5),(22,.25)): z=r.random((g//2+2,g)).astype(np.float32);o+=a*cv2.resize(np.tile(z,(1,3)),(w*3,h),interpolation=cv2.INTER_CUBIC)[:,w:2*w]
    o-=o.min();return (o/o.max())**1.6
FOG=[_noise(3),_noise(8)]
VIG=1-.66*np.clip(np.hypot((xx-W/2)/(W*.62),(yy-PH/2)/(PH*.78))-.33,0,1)[:,:,None]**1.25
GR=[cv2.GaussianBlur(np.random.default_rng(i).standard_normal((PH,W)).astype(np.float32),(0,0),.8)[:,:,None]*.028 for i in range(6)]
def fog(fr,f,amt,col='#5E7C96',sp=1.6):
    a=(np.roll(FOG[0],int(f*sp),1)[:,:W]*.6+np.roll(FOG[1],-int(f*sp*.6),1)[:,:W]*.5)*amt;a=a.clip(0,.85)[:,:,None];return fr*(1-a)+hx(col)*a
def glow(fr,x,y,r,col,g,ry=None): return fr+hx(col)*np.exp(-((xx-x)/r)**2-((yy-y)/(ry or r))**2)[:,:,None]*g
def pool(fr,x,y,r,ry,lo,hi): return fr*(lo+(hi-lo)*np.exp(-((xx-x)/r)**2-((yy-y)/ry)**2)[:,:,None])
flick=lambda f:1+.035*math.sin(f*.21)+.025*math.sin(f*.37+1)+.012*math.sin(f*.83)
def spikes(fr,f,amt):
    r=np.random.default_rng(f//2);im=Image.new('L',(W//2,PH//2),0);d=ImageDraw.Draw(im);cx,cy=W/4,PH/4
    for a in np.arange(0,2*math.pi,.045):
        a+=r.uniform(-.02,.02);R=700;q=1-amt*r.uniform(.28,.62);d.polygon([(cx+math.cos(a-.022)*R,cy+math.sin(a-.022)*R),(cx+math.cos(a)*W/4*1.45*q,cy+math.sin(a)*PH/4*1.55*q),(cx+math.cos(a+.022)*R,cy+math.sin(a+.022)*R)],fill=255)
    return fr*(1-np.asarray(im.resize((W,PH),Image.BILINEAR),np.float32)[:,:,None]/255)
def shake(f,a): return (a*math.sin(f*2.9)+a*.5*math.sin(f*5.3),a*math.cos(f*3.7))
DUST=np.random.default_rng(5).random((46,4))
def dust(fr,f,col='#FFE2B0',g=.5):
    im=np.zeros((PH,W),np.float32)
    for a,b,c,d in DUST: cv2.circle(im,(int((a*W+f*(.3+c*.8)+20*math.sin(f*.03+d*9))%W),int((b*PH-f*(.15+d*.4))%PH)),1+int(c*2.4),.3+.7*d,-1,cv2.LINE_AA)
    return fr+cv2.GaussianBlur(im,(0,0),1.4)[:,:,None]*hx(col)*g
def grade(fr,kind):
    if kind=='night': return fr*np.array([1.10,.98,.86],np.float32)
    if kind=='warm': l=fr.mean(2,keepdims=True);return (fr*.80+l*.20)*np.array([.80,1.0,1.14],np.float32)
    if kind=='cold': l=fr.mean(2,keepdims=True);return (fr*.42+l*.58)*np.array([1.16,.95,.80],np.float32)*.62
    return fr
