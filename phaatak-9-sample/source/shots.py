DIPS=[3.9,17.4,31.0]
F1=lambda s:ImageFont.truetype(B+'/fonts/Rozha.ttf',s,layout_engine=ImageFont.Layout.RAQM)
F2=lambda s:ImageFont.truetype(B+'/fonts/Kalam.ttf',s,layout_engine=ImageFont.Layout.RAQM)
BAR={}
G=json.load(open(B+'/geo.json'))
def barrier(im,ang):
    """lift the painted pole off the fog and rotate it about its post"""
    if 'pole' not in BAR:
        o=bg('ext').astype(np.float32);h,w=o.shape[:2];X0,X1=650,2045;yt=lambda x:654-(x-X0)*22/(X1-X0);m=np.zeros((h,w),np.uint8)
        cv2.fillPoly(m,[np.int32([[X0,yt(X0)],[X1,yt(X1)],[X1,yt(X1)+30],[X0,yt(X0)+30]])],255);clean=o.copy();r=np.random.default_rng(2)
        for x in range(X0-2,X1+3):
            u,v=int(yt(x))-7,int(yt(x))+38;A=o[u-6:u,max(0,x-3):x+4].mean((0,1));C_=o[v:v+6,max(0,x-3):x+4].mean((0,1));k=np.linspace(0,1,v-u)[:,None];clean[u:v,x]=A*(1-k)+C_*k+r.normal(0,1.2,(v-u,1))
        a=cv2.GaussianBlur(m,(0,0),.8);BAR['pole']=np.dstack([o*(a[:,:,None]/255),a.astype(np.float32)]);BAR['clean']=clean
    M=cv2.getRotationMatrix2D((622,671),ang,1);h,w=im.shape[:2];q=cv2.warpAffine(BAR['pole'],M,(w,h));a=q[:,:,3:]/255
    return (im*(1-a)+q[:,:,:3]).clip(0,255).astype(np.uint8)
def walkers(fr,i,x,y,k,lit):
    """the family from behind: two leg poses swapped every 11 frames, small bob, drifting away into the light"""
    if 'trio' not in BAR: BAR['trio']=np.load(B+'/trio.npy')
    st=11;p=BAR['trio'][(i//st)%2];u=i/108;sc=k*G['wh']/1280*(1-.13*u);ph=(i%st)/st;bob=math.sin(ph*math.pi)*5*k
    sm=cv2.resize(p,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);h,w=sm.shape[:2];x0=x-w/2;y0=y-h-14*k*u-bob;M=np.float32([[1,0,x0],[0,1,y0]]);o=cv2.warpAffine(sm,M,(W,PH));a=o[:,:,3:]
    sh=np.exp(-((xx-x)/(w*.46))**2-((yy-y+14*k*u-3)/(9*k))**2)[:,:,None]*.55;fr=fr*(1-sh);edge=np.clip(a-cv2.erode(a[:,:,0],np.ones((5,5)))[:,:,None],0,1)
    return fr*(1-a)+o[:,:,:3]*np.array([.86,.74,.68])*(.62+.35*lit)+edge*hx('#FFF1CF')*.18*lit
def at(n,X,Y,s):
    ex,ey=RIG[n]['focus'];h,w=sprite(n).shape[:2];return X-(ex*2.5-w/2)*s,Y+(h-ey*2.5)*s
def ext(im,f,z,cx,cy,amt=.5):
    fr=cam(im,z,cx,cy);h,w=im.shape[:2]
    return fr
def P(pt,im,z,cx,cy):
    h,w=im.shape[:2];s=max(W/w,PH/h)*z;hw,hh=W/2/s,PH/2/s;X=min(max(cx*w,hw),w-hw);Y=min(max(cy*h,hh),h-hh);return (pt[0]-X)*s+W/2,(pt[1]-Y)*s+PH/2,s
def s_ext(f,t,d,i):
    if 'c' not in BAR: BAR['c']=bg('ext')
    im=BAR['c'];z=1.02+.115*t/d*1.15;cx,cy=.5,.52;fr=cam(im,z,cx,cy)*1.05
    x,y,s=P(G['lamp'],im,z,cx,cy);on=1 if (f//21)%2==0 else .15;fr=glow(fr,x,y,95*s,'#FF2A1C',.55*on);x,y,s=P(G['win'],im,z,cx,cy);fr=glow(fr,x,y,150*s,'#E09A3C',.22*flick(f))
    return fog(fr,f,.42)
def cabin(f,z,cx=.5,cy=.5,bl=3.2):
    fr=cam(bg('cabin',bl),z,cx,cy);im=bg('cabin',bl);x,y,s=P(G['lantern'],im,z,cx,cy);return glow(fr*(.9+.1*flick(f)),x,y,260*s,'#E8963A',.16*flick(f)**4)
def warm(fr,f,side=1): return fr*(1+hx('#C87A32')*(np.clip((xx-W*.35)/(W*.9),0,1)[:,:,None] if side>0 else np.clip((W*.65-xx)/(W*.9),0,1)[:,:,None])*.55*flick(f)**3)
def s_dev1(f,t,d,i):
    u=t/d;fr=cabin(f,1.10+.05*u,.42,.5);e=blink(i,(34,96))
    s=.66*(1+.13*u);x,b=at('dev_calm',W*.43,PH*.41+sway(t)*3,s);fr,_=char(fr,'dev_calm',x,b,s,sway(t,.7),0,e,tint=(.92,.93,1.0));return warm(fr,f)
def board_img():
    if 'b' in BAR: return BAR['b']
    im=bg('board').copy();h,w=im.shape[:2];q=np.float32(G['board']);tw,th=1400,int(1400*G['bar'])
    p=Image.new('L',(tw,th),0);d=ImageDraw.Draw(p);d.text((tw/2,th*.30),'रात 2 बजे के बाद',font=F2(int(th*.21)),fill=255,anchor='mm');d.text((tw/2,th*.64),'फाटक न खोलें',font=F2(int(th*.30)),fill=255,anchor='mm')
    d.line([(tw*.24,th*.84),(tw*.77,th*.825)],fill=230,width=9)
    a=np.asarray(p,np.float32)/255;n=cv2.resize(_noise(21,1400,PH),(tw,th));r=np.random.default_rng(4).random((th//3,tw//3)).astype(np.float32);r=cv2.resize(r,(tw,th));a=a*np.clip(1.25-n*.9-(r>.93)*.7,0,1)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[tw,0],[tw,th],[0,th]]),q);a=cv2.GaussianBlur(cv2.warpPerspective(a,M,(w,h)),(0,0),.8)[:,:,None]*.93
    base=im.astype(np.float32);col=np.array([20,18,112],np.float32)*(base.mean(2,keepdims=True)/150).clip(.35,1.25);BAR['b']=(base*(1-a)+col*a).clip(0,255).astype(np.uint8);return BAR['b']
def s_board(f,t,d,i):
    u=t/d;fr=cam(board_img(),1.04+.17*u,*G['bfocus'],rot=-1.2+1.0*u);fr=fr*(.86+.14*flick(f)**2);lx=W*(.72-.22*u);L=np.exp(-((xx-lx)**2/(W*.42)**2+(yy-PH*.48)**2/(PH*.75)**2))[:,:,None];return fr*(.42+.95*L)
def s_window(f,t,d,i):
    kn=[round((k-C['window'][0])*FPS) for k in T['knocks']];pop=round((T['pop']-C['window'][0])*FPS);dx=dy=0
    for k in kn:
        if 0<=i-k<7: g=(7-(i-k))/7;dx+=9*g*(-1)**(i-k);dy+=5*g*(-1)**(i-k)
    u=t/d;z=1.06+.05*u
    if i>=pop: z+=.16*ease((i-pop)/7)
    if 'pane' not in BAR:
        pm=np.zeros(bg('window').shape,np.uint8);x0,y0,x1,y1=G['panes'];pm[y0:y1,x0:x1]=255
        for u0,u1 in G['bars']: pm[:,u0:u1]=0
        BAR['pane']=cv2.GaussianBlur(pm,(0,0),1.6)
    im=bg('window');fr=cam(im,z,*G['wfocus'],dx=dx,dy=dy);m=cam(BAR['pane'],z,*G['wfocus'],dx=dx,dy=dy)[:,:,0]
    fr=fog(fr,f,.45,'#A9C3D6',3,m)
    if i>=pop:
        j=i-pop;q=ease(j/6);ov=1+.06*math.sin(min(j,12)/12*math.pi);x,y,s=P(G['wpos'],im,z,*G['wfocus'])
        sil,a=char(np.zeros_like(fr),'wom_calm',x,y+(1-q*ov)*330+520*s*.6,.50*s*G.get('ws',1),sway(t,.6),0,0,tint=(.34,.24,.24))
        A=(a[:,:,0]*m)[:,:,None];fr=fr*(1-A)+sil*m[:,:,None]
        if j<14: fr=spikes(fr,f,.9*(1-j/22))
        if j<2: fr=fr*1.5+.06
    return fr
def s_wom(f,t,d,i):
    u=t/d;fr=cam(bg('tracks',4),1.12+.06*u,.5,.45)*.9;fr=fog(fr,f,.55,'#8FB0C8',2.6);m=talk('w1',f);e=blink(i,(26,84))
    s=.66*(1+.15*u);x,b=at('wom_calm',W*.53,PH*.42+sway(t,1,1)*3,s);fr,_=char(fr,'wom_calm',x,b,s,sway(t,.8,2),m,e,tint=(1.02,.95,.92));return fog(fr,f+300,.26,'#8FB0C8',3.4)
def s_ph1(f,t,d,i):
    u=t/d;fr=cabin(f,1.16+.06*u,.62,.5,3);s=.70*(1+.10*u);x,b=at('dev_phone',W*.52,PH*.35+sway(t)*2,s);fr,_=char(fr,'dev_phone',x,b,s,sway(t,.6),0,blink(i,(40,)),tint=(.9,.92,1));return warm(fr,f)
def s_ph2(f,t,d,i):
    u=t/d;dx,dy=shake(f,1.2);fr=cabin(f,1.36+.10*u,.66,.45,5);s=1.10*(1+.15*u);x,b=at('dev_phone',W*.55+dx,PH*.40+dy+sway(t)*3,s);fr,_=char(fr,'dev_phone',x,b,s,-1.5+sway(t,1.0),talk('d1',f),blink(i,(70,)),tint=(.92,.94,1.02));return warm(fr,f)
def s_scared(f,t,d,i):
    k=31;q=ease((i-k)/9);z=1+.05*t/d*3+q*1.05;dx,dy=shake(f,1.0+2.2*(q>0)*max(0,1-(i-k)/22));ex,ey=RIG['dev_scared']['focus']
    fr=cabin(f,1.2+.5*q,.5,.5,5+4*q);s=.70*z;x,b=at('dev_scared',W*.5+dx,PH*(.42+.06*q)+dy,s)
    if 0<q<1: # motion smear while crashing in
        a=sum(char(fr,'dev_scared',*at('dev_scared',W*.5+dx,PH*(.42+.06*q)+dy,s*(1-.022*j)),s*(1-.022*j),0)[0]*w for j,w in enumerate((.6,.25,.15)))
    else: a,_=char(fr,'dev_scared',x,b,s,sway(t,.35))
    fr=warm(a*(1-.25*q),f);return spikes(fr,f,.62*q) if q>0 else fr
def photo():
    if 'f' in BAR: return BAR['f']
    im=bg('frame').astype(np.float32);h,w=im.shape[:2];sp=sprite('dev_calm').astype(np.float32)/255;x0,y0,x1,y1=G['photo'];pw,ph=x1-x0,y1-y0
    g=sp[:,:,:3].mean(2)+(1-sp[:,:,3])*.62;s=ph/ (1600*G.get('pz',.86));cw=int(pw/s);cx=int(G.get('pcx',312)*2.5);yt=int(8*2.5);crop=g[yt:yt+int(ph/s),max(0,cx-cw//2):cx-cw//2+cw];crop=cv2.resize(crop,(pw,ph),interpolation=cv2.INTER_AREA);crop=(.16+.95*crop)[:,:,None]*np.array([.80,.93,1.0])
    r=im[y0:y1,x0:x1];hs=cv2.cvtColor(r.astype(np.uint8),cv2.COLOR_BGR2HSV);keep=((hs[:,:,1]>G.get('sat',95))&(hs[:,:,0]<28)).astype(np.float32);keep=cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((3,3))),np.ones((7,7))),(0,0),1.5)[:,:,None]
    base=r/ max(1,np.median(r));new=np.clip(crop*np.clip(base,.55,1.25)*G.get('pb',150),0,255);im[y0:y1,x0:x1]=new*(1-keep)+r*keep;BAR['f']=im.clip(0,255).astype(np.uint8);return BAR['f']
def s_frame(f,t,d,i):
    u=t/d;q=ease(i/9);z=1.0+.22*q+.17*u;fr=cam(photo(),z,*G['ffocus'],rot=2.2-1.2*u);L=np.exp(-((xx-W*(.52+.02*math.sin(t*2)))**2/(W*.34)**2+(yy-PH*(.42+.02*math.sin(t*2.7)))**2/(PH*.80)**2))[:,:,None];return fr*(.30+1.30*L)*flick(f)
def s_wire(f,t,d,i): return cam(bg('wire2'),1.05+.05*t/d,*G['wirefocus'])*(.93+.07*flick(f))
def s_ghost(f,t,d,i):
    k=27;q=ease((i-k)/9);mx=ease((i-k-1)/6);ex,ey=RIG['dev_ash']['focus'];z=1+.10*t/d+q*.75;dx,dy=shake(f,2.4*(q>0)*max(.25,1-(i-k)/20))
    fr=cabin(f,1.12+.35*q,.42,.5,4)*(1-.45*q);s=.68*z;x,b=at('dev_ash',W*.5+dx,PH*(.42+.08*q)+dy,s)
    A=sprite('dev_calm',0,blink(i,(8,)));sp=A if mx==0 else (sprite('dev_ash') if mx==1 else cv2.addWeighted(A,1-mx,sprite('dev_ash'),mx,0))
    a,_=char(fr,None,x,b,s,sway(t,.4),pre=sp,tint=(1,1,1-.12*mx));a=warm(a,f) if mx<1 else a
    return spikes(a,f,.7*q) if q>0 else a
def s_wom2(f,t,d,i):
    u=t/d;g=u**1.7;fr=cam(bg('tracks',3),1.15+.10*u,.5,.45)*(.85+.4*g);fr=fog(fr,f,.5,'#8FB0C8',4);r=60+620*g
    fr=glow(fr,W*.36,PH*.40,r,'#FFF3D0',.4+2.0*g);fr=glow(fr,W*.36,PH*.40,r*.35,'#FFFFFF',.9)
    dx,dy=shake(f,3.2*g);m=talk('w2',f);s=.68*(1+.20*u);x,b=at('wom_ghost',W*.57+dx,PH*.42+dy,s);fr,a=char(fr,'wom_ghost',x,b,s,sway(t,.7,2),m,0,tint=(1.0,.97,.95),bright=1-.12*g)
    rim=np.clip(a-np.roll(a,int(9),1),0,1)*g;fr=fr+rim*hx('#FFF0C8')*1.1;fr=glow(fr,W*.36,PH*.40,r*1.5,'#FFE9B8',.30*g)
    w=lin(i,round(d*FPS)-11,round(d*FPS)-1);return fr*(1-w)+w*1.05
def s_end(f,t,d,i):
    an=79*ease((i-10)/48)+1.8*math.sin(max(0,i-58)*.35)*math.exp(-max(0,i-58)*.09)*(i>58)
    if 'clean' not in BAR: barrier(bg('ext'),0)
    if 'night' not in BAR:
        n=BAR['clean'].copy();x,y=G['lamp'];d2=np.hypot(np.arange(n.shape[1])[None]-x,np.arange(n.shape[0])[:,None]-y)<34;n[d2]=n[d2].mean(1,keepdims=True)*.22;x,y=G['green'];cv2.circle(n,(x,y),21,(120,225,60),-1,cv2.LINE_AA);cv2.circle(n,(x-5,y-6),8,(200,250,170),-1,cv2.LINE_AA);BAR['night']=n.clip(0,255).astype(np.uint8)
    im=barrier(BAR['night'],an);z=1.16-.13*ease(t/d);cx,cy=.5,.52;fr=cam(im,z,cx,cy)
    x,y,s=P(G['glow'],im,z,cx,cy);g=1-lin(t,.2,3.0)*.72;fr=glow(fr,x,y,330*s,'#FFEFC4',.75*g);x,y,s=P(G['green'],im,z,cx,cy);fr=glow(fr,x,y,80*s,'#35E07A',.45)
    fr=fog(fr,f,.42);x,y,s=P(G['walk'],im,z,cx,cy);fr=walkers(fr,i,x,y,s,g);w=1-lin(i,0,10);fr=fr*(1-w)+w
    a=ease((t-1.95)/.35)
    if a>0:
        if 'ti' not in BAR:
            p=Image.new('L',(W,PH),0);e=ImageDraw.Draw(p);e.text((W*.565,PH*.40),'फाटक नंबर 9',font=F1(210),fill=255,anchor='mm');BAR['ti']=np.asarray(p,np.float32)/255
        k=BAR['ti'];sc=1.10-.10*a+.012*(t-2);M=cv2.getRotationMatrix2D((W/2,PH*.4),0,sc);k=cv2.warpAffine(k,M,(W,PH));sh=cv2.GaussianBlur(cv2.dilate(k,np.ones((9,9))),(0,0),9)[:,:,None];k=k[:,:,None];fr=fr*(1-.30*a);fr=fr*(1-sh*a*.9);col=np.where((yy/PH>.40)[:,:,None],hx('#C9241F'),hx('#E2352B'));fr=fr*(1-k*a)+col*k*a
    return fr
SH=dict(ext=s_ext,dev1=s_dev1,board=s_board,window=s_window,wom=s_wom,phone1=s_ph1,phone2=s_ph2,scared=s_scared,frame=s_frame,wire=s_wire,ghost=s_ghost,wom2=s_wom2,end=s_end)
