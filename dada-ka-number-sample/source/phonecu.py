# phonecu.py : phone close-up. A real finger lifts, travels to the next key and pushes it; the key sinks, lights, and the digit appears.
KX={'c':(513,250),'e':(619,250),**{a:((513,566,619)[i%3],(282,311,340,369)[i//3]) for i,a in enumerate('123456789*0#')}}
PRESS=dict(dial=[(.45,'9'),(.90,'8'),(1.32,'0'),(1.66,'0'),(2.12,'5')],screen=[(.42,'c')],dial2=[(.40,'0'),(.74,'0'),(1.18,'4'),(1.86,'c')],call=[],end=[(.42,'e')])
VIEW=dict(dial=(2.42,573,232,0),screen=(2.42,573,232,0),dial2=(2.75,576,244,-6),call=(2.9,566,190,4),end=(2.55,580,226,5))
def _pc(n):
    if n not in BAR: BAR[n]=cv2.imread(os.environ.get('AN','../anim')+f'/{n}.png',-1)
    return BAR[n]
def phone_cu(f,t,d,mode):
    s,cx,cy,rot=VIEW[mode];K=4;im=_pc('cu_phone')[:,:,:3].copy();P_=PRESS[mode];hit=None
    for a,k in P_:
        if a-.03<=t<a+.13 and k!='-': hit=k
    lit=next((k for a,k in P_ if a-.03<=t<a+.30),None)
    if hit:
        x,y=KX[hit];x0,x1,y0,y1=[int(v*K) for v in(x-25,x+25,y-14.5,y+14.5)];q=im[y0:y1,x0:x1].copy();h,w=q.shape[:2];r=cv2.resize(q,(int(w*.93),int(h*.90)),interpolation=cv2.INTER_AREA);im[y0:y1,x0:x1]=(28,24,22);oy=(h-r.shape[0])//2+6;ox=(w-r.shape[1])//2;im[y0+oy:y0+oy+r.shape[0],x0+ox:x0+ox+r.shape[1]][:h]=(r*.72)[:h-oy] if r.shape[0]>h-oy else r*.72
    # screen
    done=''.join(k for a,k in P_ if t>=a and k.isdigit());L_=[];k4=int(t*3)%4
    pre=dict(dial='',screen='98005',dial2='9800',call='',end='')[mode];DJ=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',z)
    called=any(k=='c' and t>=a+.10 for a,k in P_)
    if mode=='call': c=max(0,int(t/.5)) if t>.12 else -1;L_=[('दादा',.5,.26,F2(210),'mm'),('कॉल जुड़ गई' if c>=0 else 'कॉल हो रही है',.5,.56,F2(104),'mm'),('00:0%d'%min(9,max(0,c)),.5,.80,DJ(130),'mm')]
    elif mode=='end':
        e_=t>=.50;L_=[('दादा',.5,.33,F2(230),'mm'),('कॉल समाप्त' if e_ else 'कॉल हो रही है'+'.'*k4,.5,.68,F2(112 if e_ else 104),'mm')]
    elif called: L_=[('दादा',.5,.33,F2(230),'mm'),('कॉल हो रही है'+'.'*k4,.5,.68,F2(104),'mm')]
    else: L_=[((pre+done)+('|' if (f//9)%2 else ' '),.07,.24,DJ(168),'lm')]
    Q=np.float32([[1970,298],[2564,302],[2566,908],[1972,910]])/2.2;im=warp_text(im,Q,L_,(8,28,48),(900,918),'flat')
    M=cv2.getRotationMatrix2D((cx*K,cy*K),rot,s/K);M[0,2]+=W/2-cx*K;M[1,2]+=PH/2-cy*K;dr=2.0*math.sin(t*1.7);M[1,2]+=dr
    fr=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),.55),M,(W,PH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    T_=lambda x,y:tuple(float(v) for v in M@np.array([x*K,y*K,1.0]));sc=cv2.fillConvexPoly(np.zeros((PH,W),np.float32),np.int32([T_(*(p*2.2/K)) for p in Q]),1,cv2.LINE_AA)[:,:,None]
    X,Y=T_(566,150);R_=s*150;gl=np.exp(-((xx-X)**2+(yy-Y)**2)/(R_*1.55)**2)[:,:,None];NB=np.array([1.02,.86,.74],np.float32);light=NB*.40+gl*hx('#BFE9FF')*.62;out=fr*light*(1-sc)+fr*sc*.97
    if lit: x,y=T_(*KX[lit]);a=next(a for a,k in P_ if k==lit and a-.03<=t<a+.30);out=glow(out,x,y,s*34,{'c':'#5CF08A','e':'#FF5A4A'}.get(lit,'#8FE6FF'),.55*(1-lin(t,a+.08,a+.30)))
    if P_:
        tip=(402,97);sf=s*.80;park=(760,455);seq=[(-.10 if mode!='dial2' else -.3,park)]
        for a,k in P_: seq+=[(a-.11,KX[k]),(a+.13,KX[k])]
        if mode in('screen','end'): seq+=[(P_[-1][0]+.62,(770,470)),(9,(800,500))]
        else: seq+=[(P_[-1][0]+.55,(KX[P_[-1][1]][0]+14,KX[P_[-1][1]][1]+16)),(9,(620,420))]
        if t<=seq[0][0]: x,y=seq[0][1]
        else:
            for (a,u),(b,v) in zip(seq[:-1],seq[1:]):
                if a<=t<b: q=ease((t-a)/(b-a));x,y=u[0]+(v[0]-u[0])*q,u[1]+(v[1]-u[1])*q;break
        down=max([0]+[min(ease((t-a+.10)/.08),1-ease((t-a-.07)/.10)) for a,_ in P_]);hov=1-down;tx,ty=T_(x+2,y+3);tx+=hov*s*9;ty+=-hov*s*7+dr;rr=rot+(x-566)*.05+3.0*hov;sp=_pc('cu_finger').astype(np.float32).copy() if 'cfp' not in BAR else BAR['cfp']
        if 'cfp' not in BAR: a=sp[:,:,3:]/255;sp=np.dstack([(sp[:,:,:3]*np.array([1.42,1.20,1.10])).clip(0,255)*a,sp[:,:,3]]).clip(0,255).astype(np.uint8);BAR['cfp']=sp;z=sp.copy();z[:,:,:3]=0;BAR['cfs']=cv2.GaussianBlur(z,(0,0),14)
        ops=[('rot',604,168,470,125,230,110,-6.0*hov),('loc',402,97,34,26,0,3.0*down)]
        out=put(out,BAR['cfs'],*tip,tx+s*(3+9*hov),ty+s*(5+15*hov),sf,rr,ops,alpha=.55-.22*hov,k=4)
        hnd=put(np.zeros_like(out),BAR['cfp'],*tip,tx,ty,sf*(1+.035*hov),rr,ops,k=4);al=put(np.zeros_like(out),np.dstack([BAR['cfp'][:,:,3]]*4),*tip,tx,ty,sf*(1+.035*hov),rr,ops,k=4)
        out=out*(1-al)+hnd*(NB*.52+gl*hx('#BFE9FF')*.50)
    return out
def s_dial(f,t,d,i): return phone_cu(f,t,d,'dial')
def s_screen(f,t,d,i): return phone_cu(f,t,d,'screen')
def s_dial2(f,t,d,i): return phone_cu(f,t,d,'dial2')
