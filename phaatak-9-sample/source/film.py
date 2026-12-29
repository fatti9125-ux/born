# film.py BASE out_dir start end [step]  -> renders frames; also imported for stills
import sys,json,math,os,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
B=sys.argv[1];cv2.setNumThreads(1)
W,H,PH=1920,1080,818;Y0=(H-PH)//2;FPS=30
T=json.load(open(B+'/timeline.json'));VO=json.load(open(B+'/voice.json'))['phon'];RIG=json.load(open(B+'/rig.json'));C=T['cuts']
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
lin=lambda x,a,b:min(1,max(0,(x-a)/(b-a)))
def hx(s): return np.array([int(s[i:i+2],16) for i in(5,3,1)],np.float32)/255
@functools.lru_cache(None)
def bg(n,blur=0):
    im=cv2.imread(f'{B}/up/{n}.png');im=cv2.GaussianBlur(im,(0,0),blur) if blur else im
    return im
def cam(im,z=1,cx=.5,cy=.5,rot=0,dx=0,dy=0):
    """fill the wide frame with im; z zoom, cx/cy focus in 0..1"""
    h,w=im.shape[:2];s=max(W/w,PH/h)*z;M=cv2.getRotationMatrix2D((cx*w,cy*h),rot,s);hw,hh=W/2/s,PH/2/s
    X=min(max(cx*w,hw),w-hw);Y=min(max(cy*h,hh),h-hh)
    M[0,2]+=W/2-cx*w+(cx*w-X)*s+dx;M[1,2]+=PH/2-cy*h+(cy*h-Y)*s+dy
    return cv2.warpAffine(im,M,(W,PH),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)/255
# ---------- rigged characters ----------
MS={1:(.62,.30,0),2:(.86,.62,1),3:(1.12,.52,1),4:(.50,.62,0),5:(1.0,.26,2),6:(.95,.95,1)}   # width, open, teeth
@functools.lru_cache(40)
def sprite(n,m=0,e=0):
    im=cv2.imread(f'{B}/cut/{n}.png',-1);r=RIG[n];k=2.5
    a=im[:,:,3].copy();ring=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))),(0,0),1.0)
    rgb=im[:,:,:3].astype(np.float32);A=a[:,:,None]/255.;S=4
    def patch(box,fn):
        x0,y0,x1,y1=[int(v) for v in box];p=Image.fromarray(rgb[y0:y1,x0:x1,::-1].clip(0,255).astype(np.uint8)).resize(((x1-x0)*S,(y1-y0)*S),Image.BICUBIC);d=ImageDraw.Draw(p);fn(d,lambda P:[((x-x0)*S,(y-y0)*S) for x,y in P],p)
        rgb[y0:y1,x0:x1]=np.asarray(p.resize((x1-x0,y1-y0),Image.LANCZOS))[:,:,::-1]
    rot=lambda P,c,an:[(c[0]+(x*math.cos(an)-y*math.sin(an)),c[1]+(x*math.sin(an)+y*math.cos(an))) for x,y in P]
    if m and 'mouth' in r:
        q=r['mouth'];c=(q['c'][0]*k,q['c'][1]*k);w=q['w']*k;an=math.radians(q.get('a',0));mw,mo,te=MS[m];mw*=w;mo*=w*q.get('open',1)
        N=36;th=[math.pi*i/N for i in range(N+1)];skin=tuple(q['skin']);lip=tuple(q['lip']);ink=(16,9,9)
        up_=[(-mw*math.cos(t),-mo*.34*math.sin(t)**.8-(0 if m==4 else -.05*w*math.exp(-(math.cos(t)/.16)**2))) for t in th];lo=[(mw*math.cos(t),mo*.72*math.sin(t)**.75) for t in th]
        if m==4: up_=[(-mw*math.cos(t),-mo*.55*math.sin(t)) for t in th];lo=[(mw*math.cos(t),mo*.6*math.sin(t)) for t in th]
        g=1.0+.0*mw;fat=lambda P,f,y:[(x*(1+f),yy*(1+f)+y+(q.get('lw',.08)*w if yy>0 else -.8*q.get('lw',.08)*w)*abs(math.sin(math.acos(max(-1,min(1,x/mw)))))) for x,yy in P]
        def fn(d,L,p):
            cov=[(q.get('cw',1.35)*w*math.cos(t),q.get('ch',.45)*w*math.sin(t)+q.get('cy',0)*w) for t in np.linspace(0,2*math.pi,60)]
            d.polygon(L(rot(cov,c,an)),fill=skin)
            fp=L(rot(fat(up_+lo,.10,0),c,an));d.polygon(fp,fill=lip);q.get('lw',.08)>.12 and d.line(fp+[fp[0]],fill=tuple(int(v*.45) for v in lip),width=int(1.6*S),joint='curve')
            pts=L(rot(up_+lo,c,an));d.polygon(pts,fill=(44,12,16))
            mk=Image.new('L',p.size,0);ImageDraw.Draw(mk).polygon(pts,fill=255);q2=p.copy();dd=ImageDraw.Draw(q2)
            if te: 
                yb=-mo*.02 if te==1 else mo*.8
                dd.polygon(L(rot([(-mw,-mo),(mw,-mo),(mw*.9,yb+mo*.10),(0,yb+mo*.18),(-mw*.9,yb+mo*.10)],c,an)),fill=tuple(q.get('teeth',(226,218,200))))
                if te==2: dd.line(L(rot([(-mw,mo*.2),(mw,mo*.2)],c,an)),fill=(60,30,30),width=int(1.6*S))
            if m in(2,3,6): dd.ellipse([*L(rot([(-mw*.55,mo*.38)],c,0))[0],*L(rot([(mw*.55,mo*1.3)],c,0))[0]],fill=(150,58,56))
            p.paste(q2,(0,0),mk);d.line(pts+[pts[0]],fill=ink,width=int(3.0*S),joint='curve')
            lw=L(rot([(-w*.42,mo*.72+.26*w),(0,mo*.72+.31*w),(w*.42,mo*.72+.26*w)],c,an)) if m!=4 else None
            if lw and q.get('chin',1): d.line(lw,fill=tuple(int(v*.55) for v in skin),width=int(2.2*S),joint='curve')
        R=w*2.1;patch((c[0]-R,c[1]-R*.9,c[0]+R,c[1]+R*1.1),fn)
    if e:
        for q in r['eyes']:
            c=(q['c'][0]*k,q['c'][1]*k);w,h=q['w']*k,q['h']*k;an=math.radians(q.get('a',0));sk=tuple(q['skin'])
            def fn(d,L,p):
                E=[(w*1.06*math.cos(t),h*1.14*math.sin(t)) for t in np.linspace(0,2*math.pi,60)]
                if e==1: # half
                    yy=.05*h;d.polygon(L(rot([(x,y) for x,y in E if y<=yy+1e-6] if 0 else [(x,min(y,yy)) for x,y in E],c,an)),fill=sk);d.line(L(rot([(-w*1.1,yy*.8),(-w*.5,yy),(0,yy*1.1),(w*.5,yy),(w*1.1,yy*.8)],c,an)),fill=(14,8,8),width=int(5*S),joint='curve')
                else:
                    d.polygon(L(rot(E,c,an)),fill=sk);d.line(L(rot([(w*1.1*math.cos(t),h*.75*math.sin(t)) for t in np.linspace(.05,math.pi-.05,30)],c,an)),fill=(14,8,8),width=int(5*S),joint='curve')
            patch((c[0]-w*1.5,c[1]-w*1.2,c[0]+w*1.5,c[1]+w*1.2),fn)
    out=np.dstack([rgb*A,np.maximum(ring,a).astype(np.float32)])      # premultiplied, black contour ring
    return (out+.5).clip(0,255).astype(np.uint8)
def char(fr,n,x,bottom,s,rot=0,m=0,e=0,tint=(1,1,1),bright=1,pre=None):
    sp=pre if pre is not None else sprite(n,m,e);h,w=sp.shape[:2]
    M=cv2.getRotationMatrix2D((w/2,h*.92),rot,s);M[0,2]+=x-w/2;M[1,2]+=bottom-h*.92-(h*.08)*s
    o=cv2.warpAffine(sp,M,(W,PH),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR);o=o.astype(np.float32)/255;a=o[:,:,3:]
    return fr*(1-a)+o[:,:,:3]*np.array(tint,np.float32)*bright,a
def talk(k,f):
    p=VO.get(k)
    if not p: return 0
    i=f-round(p['at']*FPS);n=len(p['e'])
    if i<0 or i>=n: return 0
    i-=i%3;e=np.mean(p['e'][i:i+3]);c=np.mean(p['c'][i:i+3])       # hold each drawing 3 frames
    if e<.16: return 0
    if e<.42: return 1 if c<1500 else 5
    if c<900: return 4
    if c>2100: return 5 if e<.8 else 3
    return 6 if e>1.5 else 2
def blink(f,at):
    for a in at:
        d=f-a
        if 0<=d<9: return (1,1,1,2,2,2,1,1,1)[d]
    return 0
sway=lambda t,a=1,p=0:a*(.55*math.sin(t*1.25+p)+.3*math.sin(t*2.1+p*2))
# ---------- atmosphere ----------
def _noise(seed,w=2880,h=PH):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32)
    for g,a in((5,1),(10,.5),(22,.25)):
        z=r.random((g//2+2,g)).astype(np.float32);o+=a*cv2.resize(np.tile(z,(1,3)),(w*3,h),interpolation=cv2.INTER_CUBIC)[:,w:2*w]
    o-=o.min();return (o/o.max())**1.6
FOG=[_noise(3),_noise(8)]
yy,xx=np.mgrid[0:PH,0:W].astype(np.float32);VIG=1-.62*np.clip(np.hypot((xx-W/2)/(W*.62),(yy-PH/2)/(PH*.78))-.35,0,1)[:,:,None]**1.3
GR=[cv2.GaussianBlur(np.random.default_rng(i).standard_normal((PH,W)).astype(np.float32),(0,0),.8)[:,:,None]*.028 for i in range(6)]
def fog(fr,f,amt,col='#7E9BB4',sp=2.2,mask=None):
    a=np.roll(FOG[0],int(f*sp),1)[:,:W]*.6+np.roll(FOG[1],-int(f*sp*.6),1)[:,:W]*.5;a=(a*amt).clip(0,.85)
    if mask is not None:a=a*mask
    a=a[:,:,None];return fr*(1-a)+hx(col)*a
def glow(fr,x,y,r,col,g): 
    d=np.exp(-((xx-x)**2+(yy-y)**2)/(r*r))[:,:,None];return fr+hx(col)*d*g
flick=lambda f:1+.05*math.sin(f*.9)+.04*math.sin(f*2.3+1)+.03*math.sin(f*5.1)
def spikes(fr,f,amt):
    r=np.random.default_rng(f//2);im=Image.new('L',(W//2,PH//2),0);d=ImageDraw.Draw(im);cx,cy=W/4,PH/4
    for a in np.arange(0,2*math.pi,.045):
        a+=r.uniform(-.02,.02);R=700;q=(1-amt*r.uniform(.28,.62));px,py=cx+math.cos(a)*W/4*1.45*q,cy+math.sin(a)*PH/4*1.55*q
        d.polygon([(cx+math.cos(a-.022)*R,cy+math.sin(a-.022)*R),(px,py),(cx+math.cos(a+.022)*R,cy+math.sin(a+.022)*R)],fill=255)
    a=np.asarray(im.resize((W,PH),Image.BILINEAR),np.float32)[:,:,None]/255;return fr*(1-a)
def shake(f,a): return (a*math.sin(f*2.9)+a*.5*math.sin(f*5.3),a*math.cos(f*3.7))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots.py')).read())
def frame(f):
    t=f/FPS;n=[k for k,(a,b) in C.items() if a*FPS-1e-6<=f<b*FPS-1e-6][0];a,b=C[n];fr=SH[n](f,t-a,b-a,f-round(a*FPS))
    fr=fr*VIG if n not in('scared',) or 1 else fr
    fr=fr*(1+GR[f%6]*2.2)+GR[(f+3)%6]*.35
    d=1.0
    if t<.7:d=ease(t/.7)
    if t>39.55:d=1-lin(t,39.55,39.93)
    for c in DIPS: 
        x=(f-round(c*FPS))
        if -6<=x<7: d=min(d,abs(x+.5)/6.5)
    out=np.zeros((H,W,3),np.uint8);out[Y0:Y0+PH]=(fr*d).clip(0,1)*255+.5;return out
if __name__=='__main__':
    o=sys.argv[2];s=int(sys.argv[5]) if len(sys.argv)>5 else 1
    for f in range(int(sys.argv[3]),int(sys.argv[4]),s): cv2.imwrite(f'{o}/{f:05d}.jpg',frame(f),[1,96])
