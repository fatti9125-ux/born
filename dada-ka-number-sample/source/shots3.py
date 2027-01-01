# shots3.py : every character shot now plays really animated frames (anim/big/<clip>/NNN.jpg, 24 drawings a second). Loaded after rig2.py + shots2.py
import glob
AN=os.environ.get('AN','../anim')+'/big/'
@functools.lru_cache(64)
def _n(n): return len(glob.glob(f'{AN}{n}/*.jpg'))-(4 if n in('lift','rise','cut','sim') else 0)      # clips drawn towards a fixed last picture end in a hazy group of 4
@functools.lru_cache(6)
def _f(n,i): return cv2.imread(f'{AN}{n}/{i:03d}.jpg')
def clip(n,t,sp=1.0,off=0,z=1,cx=.5,cy=.5,g=1.0,rev_=0,hi=None):
    """frame of clip n at time t (s). sp = speed, off = first drawing"""
    N=_n(n)
    if not N: return np.full((PH,W,3),.12,np.float32)
    if hi: N=min(N,hi+1)      # last drawing that is still exactly on model
    i=off+int(max(0,t)*24*sp+1e-6)
    if i>N-1: k=(i-(N-1))%(2*min(12,N-1));i=N-1-(k if k<=min(12,N-1) else 2*min(12,N-1)-k)      # a short hold breathes back and forth, never freezes
    if rev_: i=N-1-i
    im=_f(n,i).astype(np.float32)/255;h=im.shape[0]
    if z!=1:
        w=W/z;hh=PH/z;x0=min(max(cx*W-w/2,0),W-w);y0=min(max(cy*h-hh/2,0),h-hh);M=np.float32([[1/z,0,x0],[0,1/z,y0]]);im=cv2.warpAffine(im,M,(W,PH),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP).clip(0,1)
    else: y0=(h-PH)//2;im=im[y0:y0+PH]
    return im*g
def s_photo(f,t,d,i): return clip('photo',t,.62,hi=62)
def s_listen(f,t,d,i): return clip('listen',t,.55,hi=62)
def s_bed(f,t,d,i): return clip('talk',t,.95) if t<3.5 else clip('talk2',t-3.5,.75,hi=57)
def s_sleep(f,t,d,i):
    fr=clip('sleep',t,.80,hi=44,rev_=1);off=ease((t-(d-.55))/.10);return fr*(1-off)+fr*np.array([.62,.45,.34],np.float32)*off
def s_boy(f,t,d,i): return clip('boy',t,.95)
RINGAT=19        # drawing in which she flinches
def s_ear(f,t,d,i):
    """phone low in her hands the whole time: she waits (0-17 and back), it rings, she flinches and stares at it"""
    R_=EV['ring0']-S['ear_ring'][0];C_=R_+1.14;on=R_<=t<C_;r=t-R_
    if r<0: q=RINGAT+r*24*.9;q=q if q>=1 else 1+abs(((1-q)+16)%32-16) if 1-q<16 else 17-min(16,(1-q)-16)
    else: q=min(RINGAT+r*24*.56,46)
    fr=clip('ring',0,1,int(q))
    if on: u=ease((q-20)/14);x,y=980+126*u,600-115*u;fr=glow(fr,x,y,330,'#9CCBFF',.34*(.6+.4*math.sin(f*1.4)));fr=spikes(fr,f,.30*min(1,(t-R_)/.1))
    return fr
PHR=(980,600)
def s_mph(f,t,d,i): return phone_cu(f,t,1.0,'call') if t<1.0 else clip('lift',t-1.0,1.05)
def s_suno(f,t,d,i): return clip('suno_s2',t,1.0,0)
def s_breathe(f,t,d,i): return clip('breath1_s2',t,.47,hi=22) if t<1.95 else clip('breath4',t-1.95,.95)
def s_khaana(f,t,d,i): return clip('khaana',t-.35,.9,hi=29) if t>.35 else clip('khaana',0)
def s_nahi(f,t,d,i): return clip('nahi',t,.62,hi=22)
def s_rise(f,t,d,i): return clip('rise1',t,.62,hi=8) if t<.56 else clip('rise2',t-.56,1.05)
def s_hall(f,t,d,i): return clip('hall',t,1.0)
def s_feet(f,t,d,i): return clip('feet',t,1.0)
def s_ringfg(f,t,d,i):
    fr=clip('ringfg',t,.55,hi=38);T_=f/FPS
    for tx,a,b,co in(('3',51.55,52.45,'#B9AE96'),('5',52.45,53.15,'#B9AE96'),('4',53.15,60,'#FFD27A')):
        if a<=T_<b:
            p=ov_((T_-a)/.22);fr=numeral(fr,tx,W*.80,PH*.27,300,min(1,(T_-a)/.1),co,.4+.6*p)
            if co!='#FFD27A': e=lin(T_,a+.25,a+.45);im=np.zeros((PH,W),np.float32);x0=W*.80-150;cv2.line(im,(int(x0),int(PH*.40)),(int(x0+300*e),int(PH*.40-210*e)),1,16,cv2.LINE_AA);fr=fr*(1-im[:,:,None])+hx('#A32520')*im[:,:,None]
    return fr
def s_mkt(f,t,d,i): return clip('mkt',t,.75)
def s_dcall(f,t,d,i): return clip('dcall',t,1.0)
def s_chair(f,t,d,i): return clip('chair',t,.72,hi=63) if t<3.6 else clip('charge',t-3.6,.5,hi=26)
def s_smile(f,t,d,i):
    """listens smiling (0.3 s), lowers the phone, close-up: red key goes down and the call ends, then her face"""
    c=.30;k=EV['cutk']+.55-S['smile'][0]-.42      # close-up starts .42 s before the click
    if t<c: return clip('smile',t,1.0,hi=14)
    if t<k: return clip('cut',t-c,26/24/(k-c),hi=26)
    if t<k+.98: return phone_cu(f,t-k,1.0,'end')
    return clip('cut',t-k-.98,.5,off=28,hi=46)
def s_ask(f,t,d,i): return clip('ask',t,.72,hi=61)
def s_papa(f,t,d,i): return clip('papa',t,.85)
def s_bills(f,t,d,i): return clip('bills',t,.46,hi=28) if t<2.6 else clip('desk',t-2.6,.45)
def s_desk(f,t,d,i): return clip('desk',t,.50,off=28)
def s_papa2(f,t,d,i): return clip('papa2',t,.60)

SIMT=2.5
def s_sim(f,t,d,i):
    T_=f/FPS;R_=122.95-S['sim'][0];C_=123.52-S['sim'][0]
    if t>=C_: return SIM0(f,t,d,i)
    if t<SIMT: return clip('sim',t,.62,hi=41)
    ring_=t>=R_;im=ringimg('अनजान नंबर','कॉल आ रही है') if ring_ else bg('ring');sh=shake(f,4.5*ring_);z=1.55;rt=-10;fl=ease((t-R_)/.06)*(.85+.15*math.sin(f*1.3)) if ring_ else 0
    fr=scene(None,z,*G['rfoc'],rot=rt,im=im,dx=sh[0],dy=sh[1]);x,y,s=pos('ring',G['rcen'],z,*G['rfoc'],*sh,rot=rt);fr=grade(fr,'night')
    lum=fr.max(2,keepdims=True);q=np.float32(G['rscreen']);P_=np.int32([pos('ring',tuple(p),z,*G['rfoc'],*sh,rot=rt)[:2] for p in q]);m=cv2.GaussianBlur(cv2.fillConvexPoly(np.zeros((PH,W),np.float32),cv2.convexHull(P_),1,cv2.LINE_AA),(0,0),14 if not ring_ else 2)[:,:,None];m=np.clip(m*1.6,0,1)
    dark=fr*(1-m)*np.array([.75,.60,.50],np.float32)*.75+m*hx('#0B1216');moon=pool(dark,W*(.30+.02*math.sin(t)),PH*.35,700,420,.35,1.5)
    out=moon*(1-fl)+fr*fl*1.1;out=fog(out,f,.20,'#4A6A80')
    if ring_: out=phone_light(out,f,x,y,.40*fl);out=spikes(out,f,.45*ease((t-R_)/.1))
    return out
