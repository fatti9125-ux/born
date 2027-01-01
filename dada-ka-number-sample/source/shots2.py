S={n:(a,b) for n,a,b in TL['shots']};G=json.load(open(B+'/geo.json')) if os.path.exists(B+'/geo.json') else {};BAR={}
F1=lambda s:ImageFont.truetype(B+'/fonts/Rozha.ttf',s,layout_engine=ImageFont.Layout.RAQM)
F2=lambda s:ImageFont.truetype(B+'/fonts/Kalam.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def warp_text(im,quad,lines,col,size=(900,600),mode='mul',alpha=.92):
    """draw text lines [(text,x,y,font,anchor)] in a flat panel, then lay it onto quad (picture px) of im"""
    h,w=im.shape[:2];p=Image.new('L',size,0);d=ImageDraw.Draw(p)
    for tx,x,y,f,an in lines: d.text((x*size[0],y*size[1]),tx,font=f,fill=255,anchor=an)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[size[0],0],[size[0],size[1]],[0,size[1]]]),np.float32(quad)*2.2);a=cv2.warpPerspective(np.asarray(p,np.float32)/255,M,(w,h),flags=cv2.INTER_AREA);a=cv2.GaussianBlur(a,(0,0),.7)[:,:,None]*alpha;b=im.astype(np.float32);c=np.array(col[::-1],np.float32)
    if mode=='mul': c=c*(b.mean(2,keepdims=True)/170).clip(.25,1.2)
    return (b*(1-a)+c*a).clip(0,255).astype(np.uint8)
def lamp(fr,x,y,f,g=.20,r=430): return glow(fr,x,y,r,'#E89A45',g*flick(f)**3)
def sunny(fr,f): fr=grade(fr,'warm');fr=glow(fr,W*.9,PH*.1,900,'#FFC46B',.20);return dust(fr,f,g=.38)
def room(f,z,cx=.5,cy=.5,bl=3.5,lit=1,dx=0,dy=0):
    fr=scene('room',z,cx,cy,blur=bl,dx=dx,dy=dy);x,y,s=pos('room',G['lamp'],z,cx,cy,dx,dy)
    if lit<1: fr=fr*(lit+(1-lit)*.42)*np.array([1+.25*(1-lit),1,1-.25*(1-lit)],np.float32)
    return lamp(fr,x,y,f,.22*lit,330) if lit else fr
def phone_light(fr,f,x,y,g=.25): return glow(fr,x,y,360,'#8FC4F0',g*(.9+.1*math.sin(f*.7)))
# ---------------- shots: fn(frame, seconds in shot, length, frame in shot)
def s_clock(f,t,d,i):
    if 'dial' not in BAR:
        im=bg('clock').copy();cx,cy,r=[v*2.2 for v in G['clock']];p=Image.fromarray(im[:,:,::-1]);e=ImageDraw.Draw(p);fo=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',int(r*.24))
        for k in range(60):
            a=math.radians(k*6);r0=r*(.90 if k%5 else .86);e.line([(cx+math.sin(a)*r0,cy-math.cos(a)*r0),(cx+math.sin(a)*r*.94,cy-math.cos(a)*r*.94)],fill=(34,26,22),width=3 if k%5 else 7)
        for k in range(1,13): a=math.radians(k*30);e.text((cx+math.sin(a)*r*.70,cy-math.cos(a)*r*.70),str(k),font=fo,fill=(34,26,22),anchor='mm')
        BAR['dial']=np.asarray(p)[:,:,::-1].copy()
    cx,cy,r=[v*2.2 for v in G['clock']];p=Image.fromarray(BAR['dial'][:,:,::-1]);e=ImageDraw.Draw(p)
    k=math.floor(t*1.0+.1);fx=(t+.1)%1;ov=1+.5*math.exp(-fx*16)*math.sin(fx*60) if fx<.4 else 1;sec=57+k+(ov-1);mn=59+min(1,max(0,(sec-59.5)/.5)) if sec<60 else 60;hr=8+mn/60
    def hand(a,l,w,c,b=.16):
        a=math.radians(a);ux,uy=math.sin(a),-math.cos(a);e.polygon([(cx-ux*r*b-uy*w,cy-uy*r*b+ux*w),(cx-ux*r*b+uy*w,cy-uy*r*b-ux*w),(cx+ux*r*l+uy*w*.3,cy+uy*r*l-ux*w*.3),(cx+ux*r*l-uy*w*.3,cy+uy*r*l+ux*w*.3)],fill=c)
    hand(hr*30,.50,13,(22,16,14));hand(mn*6,.78,9,(22,16,14));hand(sec*6,.82,4,(150,28,24),.22);e.ellipse([cx-15,cy-15,cx+15,cy+15],fill=(22,16,14))
    z=1.02+.20*t/d;fr=scene(None,z,*G['clockf'],rot=-3+2.2*t/d,im=np.asarray(p)[:,:,::-1].copy());x=W*(.60-.1*t/d);return pool(grade(fr,'night'),x,PH*.5,760,560,.24,1.08*flick(f))
def dialshot(f,t,d,i,z0,cx,cy,rot,n0):
    ks=[.25+k*.27 for k in range(7)];c=sum(t>=k for k in ks);press=any(k-.05<=t<k+.10 for k in ks);soft=any(k-.09<=t<k+.14 for k in ks)
    im=warp_text(bg('dial'),G['dscreen'],[('9000000'[:c]+('|' if (f//8)%2 else ''),.06,.55,ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',200),'lm')],(10,26,44),(900,800),'flat')
    u=t/d;dy=5*soft;fr=scene(None,z0+.14*u,cx,cy,rot=rot+.8*u,im=im,dy=dy,ops=[('breath',480,390,300,120,2.5*math.sin(t*1.9)),('loc',*G['thumb'],62,48,-5*(.35*soft+.65*press),9*(.35*soft+.65*press)),('loc',395,262,40,30,2*math.sin(t*5),1.5*math.sin(t*4))]);fr=grade(fr,'night');z=z0+.14*u;q=np.mean(G['dscreen'],0);x,y,s=pos('dial',q,z,cx,cy);return phone_light(pool(fr,x,y,760,520,.38,.92),f,x,y,.16+.08*soft)
def s_dial(f,t,d,i): return dialshot(f,t,d,i,1.04,.5,.5,-1,0)
def s_dial2(f,t,d,i): return dialshot(f,t,d,i,1.34,*G['dfoc'],3,0)
def ringimg(title,sub): return warp_text(bg('ring'),G['rscreen'],[(title,.5,.36,F2(190 if len(title)<6 else 128),'mm'),(sub,.5,.74,F2(92),'mm')],(10,22,40),(900,520),'flat')
def s_screen(f,t,d,i):
    u=t/d;k=int(t*3)%4;im=ringimg('दादा','कॉल हो रही है'+'.'*k);z=1.75+.30*u;fr=scene(None,z,*G['rfoc'],rot=-20+4*u,im=im);x,y,s=pos('ring',G['rcen'],z,*G['rfoc'],rot=-20+4*u);return phone_light(grade(fr,'night'),f,x,y,.16)
def photo_im():
    if 'ph' in BAR: return BAR['ph']
    im=bg('photo').astype(np.float32);h,w=im.shape[:2];sp=sprite('dada_port').astype(np.float32)/255;g=sp[:,:,:3].mean(2)+(1-sp[:,:,3])*.62;src=np.float32([[170,-85],[516,-85],[516,480],[170,480]])*2.5;Q=np.float32(G['photo'])*2.2;M=cv2.getPerspectiveTransform(src,Q)
    c=cv2.warpPerspective(cv2.GaussianBlur(g,(0,0),1.6),M,(w,h),flags=cv2.INTER_AREA,borderValue=.62);mk=np.zeros((h,w),np.float32);cv2.fillConvexPoly(mk,np.int32(Q),1,cv2.LINE_AA);mk=cv2.GaussianBlur(mk,(0,0),1)
    hs=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV);kp=((hs[:,:,1]>70)&(hs[:,:,0]<30)).astype(np.float32);kp=cv2.morphologyEx(kp,cv2.MORPH_OPEN,np.ones((5,5)));kp=cv2.GaussianBlur(cv2.dilate(kp,np.ones((9,9))),(0,0),1.5)
    sh=(im.mean(2)/np.median(im.mean(2)[mk>.9])).clip(.35,1.15);new=(.06+1.05*c)[:,:,None]*np.array([.72,.90,1.0])*175*sh[:,:,None];a=(mk*(1-kp))[:,:,None];im=im*(1-a)+new*a
    e=cv2.perspectiveTransform(np.float32([[[289*2.5,208*2.5],[391*2.5,208*2.5]]]),M)[0]/2.2;s_=(e[1][0]-e[0][0])/102;BAR['pe']=[(x,y,s_) for x,y in e];BAR['ph']=im.clip(0,255).astype(np.uint8);return BAR['ph']
def s_photo(f,t,d,i):
    im=photo_im();u=t/d;z=1.10+.42*u+.10*ease((t-3.2)/.5);g=key(t,(2.55,0),(2.75,1),(9,1));ops=[('loc',x,y,11*s,10*s,-5.0*s*g,1.6*s*g) for x,y,s in BAR['pe']]
    fr=scene(None,z,*G['pfoc'],rot=1.6-2*u,im=im,ops=ops);fr=grade(fr,'night');x,y,s=pos('photo',G['diya'],z,*G['pfoc']);fl=flick(f)**4;dim=key(t,(1.9,1),(2.35,.35),(2.6,.35),(3.0,.8));fr=fr*(.55+.55*fl*dim);fr=glow(fr,x,y,300,'#F0A040',.30*fl*dim)
    sh=np.clip(1-np.abs((xx-(W*1.25-W*1.5*lin(t,1.5,3.1)))/330),0,1)[:,:,None];return fr*(1-.72*sh)     # a shadow crosses, and the eyes have moved
def s_listen(f,t,d,i):
    u=t/d;fr=room(f,1.12+.07*u,.60,.5);g=key(t,(1.0,(0)),(1.5,-4),(3.0,-4),(3.4,1));m=0
    fr=actor(fr,'dadi_ph',t+2,W*.46,PH*.43,.74*(1+.13*u),0,blink(i,(22,70,118)),gaze=(g,key(t,(1,0),(1.5,2.5),(3,2.5),(3.4,0))),nod=key(t,(1.4,0),(2,5),(3.4,2)),tilt=key(t,(0,-1.5),(2,1.5),(4,0)),turn=(key(t,(0,0),(2,-4),(4,2)),0),tint=(.98,.93,.90));return grade(fr,'night')
def s_bed(f,t,d,i):
    u=t/d;fr=room(f,1.05+.06*u,.40,.5,2.6);m=talk(None,f,True) if t>.9 and t<d-.5 else 0;k=key(t,(1.5,0),(1.66,1),(3.1,1),(3.26,0),(4.3,0),(4.46,1),(5.7,1),(5.86,0));A='bed2' if k>.5 else 'bed';x=W*.47;y=PH*.37;s=.80*(1+.08*u)
    kw=dict(tilt=key(t,(0,0),(1.6,2),(3.2,-2),(4.6,2.5),(6,-1)),nod=key(t,(0,0),(1.7,-2),(3.3,4),(5,-1)),turn=(key(t,(0,-3),(1.7,4),(3.4,-3),(4.6,4),(6,0)),0),hand=(0,-7*abs(math.sin(t*3.1)) if k>.5 else 0),brow=key(t,(1.5,0),(1.8,3),(3.1,0),(4.5,4),(5.6,0)),gaze=(key(t,(0,0),(1.6,3),(3.3,-3),(5,2)),0),tint=(.98,.94,.90))
    e=blink(i,(28,96,150))
    fr=actor(fr,A,t,x,y,s,m,e,**kw);return grade(fr,'night')
def s_sleep(f,t,d,i):
    u=t/d;on=1-lin(t,.62,.70);ops=[('breath',*G['quilt'],3.2*math.sin(t*1.7)),('loc',*G['sleepface'],40,40,0,1.5*math.sin(t*1.7))];fr=scene('sleep',1.30+.09*u,.625,.47,ops=ops)
    w=fr*np.array([.72,.98,1.22],np.float32)*1.15;x,y,s=pos('sleep',G['sleeplamp'],1.30+.09*u,.625,.47);w=glow(w,max(x,-80),y,760,'#E89A45',.34);n=fr*np.array([1.10,.92,.76],np.float32)*.80;return fog(w*on+n*(1-on),f,.10*(1-on))
def s_boy(f,t,d,i):
    u=t/d;g=key(t,(.5,0),(.6,-4),(1.2,-4),(1.3,4.5),(2.0,4.5),(2.1,0));E=G['boyeyes'];ops=[('loc',x,y,17,17,g,0) for x,y in E]+[('breath',*G['blanket'],3.0*math.sin(t*3.2)),('head',*G['boyhead'],1.5*n1(t,1)+.35*math.sin(t*47)*(t>1.3),0,5*ease((t-1.3)/.6),190,620,60)]
    z=1.08+.22*u;fr=scene(None,z,*G['boyfoc'],ops=ops,im=sprite('boy',0,2 if t<.30 else 1 if t<.42 else blink(i,(34,)),False));fr=grade(fr,'night');sh=.10*math.sin(t*1.1);return fog(fr*(.95-.25*np.clip((xx/W-.72+sh)*3,0,1)[:,:,None]),f,.12)
def s_ear(f,t,d,i):
    R_=EV['ring0']-S['ear_ring'][0];C_=R_+1.14;u=t/d;q=ease((t-R_)/.22);sh=shake(f,5*(R_<=t<C_)*(.5+.5*math.sin(f*1.7))+9*max(0,1-(t-C_)/.35)*(t>=C_));z=1+.14*min(t,R_)/R_+.42*q+.10*ease((t-C_)/1.2)*(t>C_)
    fr=room(f,1.25+.3*q,.62,.45,5+3*q,1,*sh);A='dadi_ph_fear' if t>=R_+.06 else 'dadi_ph'
    fr=actor(fr*(1-.45*q),A,t,W*(.48+.03*q)+sh[0],PH*(.44+.04*q)+sh[1],.86*z,0,blink(i,(14,48)) if t<R_ else 0,gaze=(key(t,(0,0),(R_-.02,0),(R_+.5,-2),(C_,-3.5)),0),turn=(-5*q,0),nod=-3*q,brow=4*q,tremble=1.3*(t>R_),br=1 if t<R_ else .25,tint=(.97,.95,.95))
    fr=grade(fr,'night')
    if R_<=t<C_: fr=glow(fr,W*.34,PH*.60,520,'#9CCBFF',.30*(.72+.28*math.sin(f*.5)))
    if t>=R_: fr=spikes(fr,f,(.50 if t<C_ else .72)*min(1,(t-R_)/.1))
    return fr
def s_mph(f,t,d,i):
    L_=EV['lift']-S['mph'][0];a=ease((t-L_+.55)/.40);z=1.30+.16*t/d;fl=.80+.20*math.sin(f*.5);sh=2.6*math.sin(f*2.9)*(t<L_);rot=-20+2*t;up=ease((t-L_)/1.1)
    im=ringimg('अनजान नंबर','कॉल आ रही है' if t<L_+.1 else 'बात चल रही है');jig=('loc',520,220,330,240,0,-5*up*0);fr=scene(None,z,*G['mfoc'],rot=rot,im=im,dx=sh,dy=-16*up);x,y,s=pos('ring',G['rcen'],z,*G['mfoc'],dx=sh,dy=-16*up,rot=rot);fr=fr*np.array([1.25,.95,.72],np.float32)*.80
    if a>0: hx0,hy0,_=pos('ring',(487,240),z,*G['mfoc'],dy=-16*up,rot=rot);k=1-a;fr=put(fr,sprite_raw('mhand'),*G['mtip'],hx0+620*k+3*math.sin(t*5),hy0+330*k,2.35,-4+12*k+1.5*math.sin(t*3),[('box',525,190,600,260,26,-5*ease((t-L_+.15)/.15),5*ease((t-L_+.15)/.15))],k=2.2,tint=(1.15,1,.88))
    fr=phone_light(grade(fr,'night'),f,x,y,.34*fl);return fr
@functools.lru_cache(4)
def sprite_raw(n): return cv2.imread(f'{B}/cut/{n}.png',-1)
def s_suno(f,t,d,i):
    u=t/d;m=talk('suno',f);fr=room(f,1.2+.04*u,.6,.47,4);return grade(actor(fr,'dadi_ph',t+5,W*.47,PH*.43,.92*(1+.06*u),m,0,brow=key(t,(0,1),(.35,7)),turn=(key(t,(0,0),(.5,-6)),0),nod=key(t,(0,0),(.3,-4),(.8,1)),gaze=(-2,0),tremble=.5,tint=(.98,.93,.90)),'night')
def man(fr,f,t,X,Y,s,m=0,heave=7,**k):
    fr=actor(fr,'man',t,X,Y,s,m,0,br=0,amp=.8,nod=-heave*.55*math.sin(t*3.3),**k);return fr
def s_breathe(f,t,d,i):
    u=t/d;fr=scene('manroom',1.05+.16*u,.5,.5,blur=2.5)*.72;fr=fog(fr,f,.20,'#5E87A8');b=math.sin(t*3.3);fr=man(fr,f,t,W*.52,PH*.47,.78*(1+.24*u),0,7,turn=(key(t,(0,-5),(3,4)),0),tilt=key(t,(0,3),(2,-2),(3.5,1)),bright=.92)
    p=max(0,-math.cos(t*3.3));fr=glow(fr,W*.50-60*p,PH*(.60+.02*u),150+120*p,'#A9C8E0',.10*p,90+50*p);fr=phone_light(fr,f,W*.44,PH*.56,.16);return grade(fr,'night')
def s_khaana(f,t,d,i):
    u=t/d;m=talk('khaana',f);fr=room(f,1.16+.04*u,.55,.5,4);return grade(actor(fr,'dadi_ph',t+9,W*.55,PH*.42,.84*(1+.08*u),m,blink(i,(46,)),tilt=key(t,(0,0),(.5,-5),(1.6,-3)),nod=key(t,(.4,0),(.8,3),(1.3,-1)),brow=key(t,(0,0),(.6,5)),gaze=(-1.5,1),tint=(.98,.93,.90)),'night')
def s_nahi(f,t,d,i):
    N_=SP['nahi'][0]-S['nahi'][0];E_=SP['nahi'][1]-S['nahi'][0];m=talk('nahi',f);q=ease((t-E_)/.25);z=1.55+.20*t/d+.30*q;sh=shake(f,5*q*max(0,1-(t-E_)/.5));fr=scene('manroom',1.3,.5,.5,blur=7)*.45;fr=man(fr,f,t,W*.50+sh[0],PH*.36+sh[1],.80*z,m,5*(1-q)*(t<N_-.1 or t>E_),turn=(3,0),bright=.98);fr=phone_light(fr,f,W*.33,PH*.55,.20);fr=grade(fr,'night');return spikes(fr,f,.62*max(.0,min(1,.25+q*.75)))
def s_rise(f,t,d,i):
    C=.92
    if t<C:   # close on him: the phone rings, he winces and leans forward
        pre=key(t,(.2,0),(.75,1));x0,y0,x1,y1=G['sbody'];ops=[('head',(x0+x1)/2,y1,y0+70,y1-20,7*pre,5*pre,6*pre,255,520,60),('loc',*G['dhead'],50,50,2*n1(t),1.5*n1(t,2)),('breath',385,190,70,60,2.5*math.sin(t*3))]
        return sunny(scene('dada_sit',1.85+.12*t/C,.43,.27,ops=ops),f)
    w=t-C;z=1.13+.12*w/(d-C);cx,cy=.44,.30;r=dict(hip=(440,300));fr=scene('chair2',z,cx,cy);x,y,sc=pos('chair2',(430,405),z,cx,cy)
    ops=[('head',440,330,90,330,-10*math.exp(-w*4.5)+1.6*math.sin(w*8)*math.exp(-w*.9),0,24*math.exp(-w*5)),('loc',*G['dhead2'],45,45,2*math.sin(w*6),2.5*math.sin(w*3.4)),('box',362,225,402,275,24,0,2.5*math.sin(w*7))]
    if 'dr' not in BAR: BAR['dr']=riser()
    return sunny(put(fr,BAR['dr'],430,405,x,y,sc,0,ops,k=2.2),f)
def riser():
    im=cv2.imread(B+'/cut/dada_rise_m.png',-1).astype(np.float32);a=im[:,:,3:]/255;return np.dstack([im[:,:,:3]*a,im[:,:,3]]).clip(0,255).astype(np.uint8)
def walker(fr,t,x,y,sc,st,ax,ay):
    r=G['walk'];w=math.pi*t/st;b=abs(math.cos(w));a=math.sin(w);ops=[('head',*r['hip'],r['neck'],r['hip'][1],2.4*a+1.5,0,2*b),('rot',232,455,188,535,95,92,-13*a),('rot',350,470,360,542,56,82,12*a),('box',305,520,418,620,18,0,-9*max(0,math.cos(w))),('box',130,500,250,620,30,0,-9*max(0,-math.cos(w))),('rot',450,318,457,470,44,175,9*a),('loc',435,100,70,60,1.5*a,1.5*b),('wave',300,420,90,50,2.2,w*2)]
    return put(fr,sprite('walk1'),ax,ay,x,y-5*b,sc,1.0*a,ops)
def s_hall(f,t,d,i):
    u=t/d;z=1.03+.05*u;fr=scene('hall',z,.5,.5,blur=.8);st=.62;xw=W*(.22+.27*u+.008*math.sin(t*2*math.pi/st));gy=G['hfloor'][1]*PH
    fr=fr*(1-np.exp(-((xx-xw)/150)**2-((yy-gy)/15)**2)[:,:,None]*.55);fr=walker(fr,t,xw,gy,1.12,st,*G['walk']['foot']);x,y,s=pos('hall',G['hphone'],z,.5,.5);fr=glow(fr,x,y,110,'#BFE0FF',.45*max(0,math.sin(t*6.4)));return sunny(fr,f)
def s_feet(f,t,d,i):
    st=.62;q=(t%(2*st))/(2*st);a,b=G['foota'],G['footb'];l=lambda p:(math.sin(p*2*math.pi),max(0,math.sin(p*2*math.pi+1.2)));A,B_=l(q),l(q+.5);c=l(q+.25);ops=[('box',*a,26,26*A[0],-15*A[1]),('box',*b,26,26*B_[0],-15*B_[1]),('box',*G['canebox'],18,22*c[0],-16*c[1])]
    return sunny(scene('feet',1.12+.06*t/d,.5+.05*t/d,.55,ops=ops,dy=4*math.sin(t*math.pi/st)),f)
def numeral(fr,tx,x,y,size,a,col='#F2E3C0',pop=1):
    k=('n',tx,size)
    if k not in BAR: p=Image.new('L',(size*2,size*2),0);ImageDraw.Draw(p).text((size,size),tx,font=F1(size),fill=255,anchor='mm');BAR[k]=np.asarray(p,np.float32)/255
    M=np.float32([[pop,0,x-size*pop],[0,pop,y-size*pop]]);m=cv2.warpAffine(BAR[k],M,(W,PH));sh=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),6)[:,:,None];m=m[:,:,None]*a;return fr*(1-sh*a*.85)*(1-m)+hx(col)*m
def s_ringfg(f,t,d,i):
    u=t/d;z=2.5+.25*u;c=G['hphone'];cx,cy=c[0]/960-.03,c[1]/416-.02;k=[(EV['c1']-2.2+j*.98)-S['ringfg'][0] for j in range(4)];on=any(a<=t<a+.62 for a in k) or True;j=2.5*math.sin(f*2.9)*(math.sin(t*6.4)>0);fr=scene('hall',z,cx,cy,blur=0,dx=j);r=G['walk'];fr=walker(fr,t,W*(-.02+.20*u),PH*.60,3.0,.62,*r['hand'])
    x,y,s=pos('hall',c,z,cx,cy);fr=glow(fr,x,y,230,'#CFE6FF',.40*(math.sin(t*6.4)>0));fr=sunny(fr,f)
    at=[49.84+1.5,51.98,52.75,53.28]   # na teen / na paanch / chaar
    for tx,a,b,co in(('3',51.55,52.45,'#B9AE96'),('5',52.45,53.15,'#B9AE96'),('4',53.15,60,'#FFD27A')):
        T_=f/FPS
        if a<=T_<b:
            p=ov_((T_-a)/.22);fr=numeral(fr,tx,W*.535,PH*.255,300,min(1,(T_-a)/.1),co,.4+.6*p)
            if co!='#FFD27A': e=lin(T_,a+.25,a+.45);im=np.zeros((PH,W),np.float32);x0=W*.535-150;cv2.line(im,(int(x0),int(PH*.39)),(int(x0+300*e),int(PH*.39-210*e)),1,16,cv2.LINE_AA);fr=fr*(1-im[:,:,None])+hx('#A32520')*im[:,:,None]
    return fr
def crowd(fr,f,t,dr=1,g=.55):
    for k,(x0,sp,h) in enumerate(((-.1,.16,1.2),(1.15,-.13,1.05),(-.7,.20,1.3))):
        x=W*(x0+sp*t*1.6);y=PH*1.02;s=PH*h;b=9*math.sin(t*9+k);m=np.exp(-(((xx-x)/(s*.13))**4+((yy-(y-s*.38+b))/(s*.34))**4))+np.exp(-(((xx-x)/(s*.065))**2+((yy-(y-s*.80+b))/(s*.085))**2));fr=fr*(1-np.clip(m,0,1)[:,:,None]*g)
    return fr
def s_mkt(f,t,d,i):
    u=t/d;fr=scene('market',1.10+.06*u,.5+.03*u,.5,blur=3.4);fr=crowd(fr,f,t,g=.35);m=talk(None,f,True)*(t<1.2);k=key(t,(1.6,0),(1.9,1),(5,1));fr=actor(fr,'mkt',t,W*.46,PH*.36,.80*(1+.08*u),m,blink(i,(20,88)),tilt=key(t,(0,-2),(1.7,2),(3.5,-1)),turn=(key(t,(0,-3),(1.9,5),(3.5,3)),0),gaze=(3*k,3.5*k),nod=3*k,hand=(0,-9*k-3*math.sin(t*6)*k),brow=3*k);fr=crowd(fr,f,t+5,g=.0);return dust(fr*np.array([.90,1.0,1.06],np.float32),f,g=.25)
def s_count(f,t,d,i):
    T_=f/FPS;fr=scene('market',1.5+.05*t/d,.6,.5,blur=8)*.88;n=max(1,sum(T_>=EV[f'f{k}']-.03 for k in(1,2,3,4)));a=EV[f'f{n}']-.03;p=ov_((T_-a)/.20) if T_>=a else 0;w=max(0,T_-a);sp=sprite(f'count{n}');fr=put(fr,sp,240,300,W*.40,PH*.66+40*(1-p),1.62*(.93+.07*p),-3+4*math.sin(w*9)*math.exp(-w*5),[('box',60,0,420,200,60,2*n1(T_*2),-4*math.exp(-w*6)),('breath',240,330,130,120,2*math.sin(T_*2))])
    if T_>=a: fr=numeral(fr,str(n),W*.72,PH*.47,380,min(1,(T_-a)/.08),'#FFE2A6' if n<4 else '#FFC04D',.35+.65*p)
    return dust(fr*np.array([.90,1.0,1.06],np.float32),f,g=.25)
def s_dcall(f,t,d,i):
    u=t/d;A=SP['haan'][0]-S['dada_call'][0];m=talk('haan',f);fr=scene('hall',1.5+.08*u,.72,.45,blur=6);k=key(t,(.25,0),(.75,1));return sunny(actor(fr,'dada_call',t,W*.50,PH*(.44+.10*(1-k)),.80*(1+.10*u),m,blink(i,(34,)),tilt=key(t,(0,5),(.8,0),(A,-3),(A+.5,2)),nod=key(t,(A-.1,0),(A+.15,-5),(A+.5,3)),turn=(key(t,(0,5),(1.2,-4),(3,0)),0),brow=key(t,(A-.3,0),(A,6),(A+.7,3)),hand=(0,26*(1-k)),gaze=(-1.5,0)),f)
def s_chair(f,t,d,i):
    k=ease((t-.35)/1.1);u=t/d;z=1.16+.30*u;A=bg('dada_rise');B_=bg('chair2');im=cv2.addWeighted(A,1-k,B_,k,0) if k<1 else B_;x0,y0,x1,y1=G['chair'];am=3.0*math.exp(-max(0,t-1.1)*.14)*ease((t-1.1)/.5);ops=[('rot',(x0+x1)/2,y1,(x0+x1)/2,(y0+y1)/2,(x1-x0)*.80,(y1-y0)*.82,am*math.sin((t-1.1)*2*math.pi/2.5))]
    cx=.44-.10*ease(u);fr=scene(None,z,cx,.28+.34*ease((t-.6)/2.2),im=im,ops=ops);w=sunny(fr,f) if k<1 else 0;c=fog(pool(grade(fr,'cold')*1.5,W*.42,PH*.55,760,520,.42,1.05),f,.30);return w*(1-k)+c*k
def almo(f,live,lab,sub): return warp_text(bg('almopen'),G['ascreen'],[(lab,.5,.38,F2(170),'mm'),(sub,.5,.75,F2(96),'mm')],(10,24,42) if live else (120,130,140),(900,520),'flat')
def s_almopen(f,t,d,i):
    u=t/d;k=min(4,int(t*2.2)%5);im=almo(f,1,'दादा','चार्ज हो रहा है');z=1.45+.45*u;fr=scene(None,z,*G['afoc'],im=im,rot=-6+3*u);x,y,s=pos('almopen',G['acen'],z,*G['afoc'],rot=-6+3*u);fr=phone_light(grade(fr,'night'),f,x,y,.22+.06*math.sin(t*3));o=ease(t/1.0)
    e1=W*(.5-.62*o);e2=W*(.5+.62*o);return fr*np.clip((xx-e1)/40,0,1)[:,:,None]*np.clip((e2-xx)/40,0,1)[:,:,None]
def s_almshut(f,t,d,i):
    u=t/d;z=1.06+.30*u;k=[EV['almring']-1.1+j*.92-S['almshut'][0] for j in range(4)];on=sum(max(0,min(1,(t-a)/.05))*max(0,min(1,(a+.70-t)/.14)) for a in k if a<=t<a+.70);sh=shake(f,2.6*on);x0,y0,x1,y1=G['gap'];ops=[('box',x0-130,y0,x0,y1,16,1.4*on*math.sin(f*2.7),0),('box',x0+2,y0,x0+130,y1,16,-1.4*on*math.sin(f*2.3),0)];fr=grade(scene('almshut',z,*G['gfoc'],dx=sh[0],dy=sh[1],ops=ops),'night')*(.86+.3*on)
    a=pos('almshut',(x0,y0),z,*G['gfoc'],*sh);b=pos('almshut',(x1,y1),z,*G['gfoc'],*sh);gx=(a[0]+b[0])/2;v=np.clip((yy-a[1])/40,0,1)*np.clip((b[1]-yy)/40,0,1);L_=(np.exp(-((xx-gx)/9)**2)*1.5+np.exp(-((xx-gx)/70)**2)*.42+np.exp(-((xx-gx)/330)**2)*.17)*v;return fog(fr+L_[:,:,None]*hx('#9FD0FF')*on,f,.16)
def s_smile(f,t,d,i):
    u=t/d;C_=EV['cutk']+.55-S['smile'][0];fr=room(f,1.18+.06*u,.58,.5,4);A='dadi_ph_smile' if t<C_+.75 else 'dadi_ph';k=key(t,(C_+.75,0),(C_+1.2,1));fr=actor(fr,A,t+4,W*.47,PH*(.43+.012*k),.84*(1+.12*u),0,0 if A!='dadi_ph' else blink(i,(int((C_+.75)*30)-5,100)),tilt=key(t,(0,-1),(1.2,-4),(C_+.9,0),(d,2)),nod=key(t,(0,0),(1.3,3),(C_+1,5)),gaze=(0,3*k),hand=(0,14*k),br=1.5,tint=(.98,.93,.90));fr=grade(fr,'night')
    r=t-C_+.9;on=.16*(t<C_)*max(0,math.sin(t*6.8));return phone_light(fr,f,W*.33,PH*.55,on)
def s_almdead(f,t,d,i):
    K=EV['dead']-S['almdead'][0];u=t/d;z=1.28+.14*u;on=(t<K-.55)*.0+(.9 if K-1.1<t<K-.95 else .55 if K-.8<t<K-.72 else .8 if K-.45<t<K-.40 else 0);fr=grade(scene('almshut',z,*G['gfoc']),'night')*(1.25-.35*ease((t-K+.3)/.8));x0,y0,x1,y1=G['gap'];a=pos('almshut',(x0,y0),z,*G['gfoc']);b=pos('almshut',(x1,y1),z,*G['gfoc']);gx=(a[0]+b[0])/2;v=np.clip((yy-a[1])/40,0,1)*np.clip((b[1]-yy)/40,0,1)
    op=10+62*ease((t-K)/1.6);fr=fr*(1-np.clip(1.25-np.abs(xx-gx)/op,0,1)*v)[:,:,None];L_=(np.exp(-((xx-gx)/9)**2)*1.3+np.exp(-((xx-gx)/90)**2)*.35)*v;return fog(fr+L_[:,:,None]*hx('#9FD0FF')*on,f,.22)
def dine(f,t,z,cx=.5,cy=.5,bl=3.2):
    fr=scene('dining',z,cx,cy,blur=bl);x,y,s=pos('dining',G['bulb'],z,cx,cy);b=1 if not(f%97 in(3,4,7)) else .7;return lamp(fr*(.95*b),x+14*math.sin(t*1.5),y,f,.26*b,380)
def s_ask(f,t,d,i):
    u=t/d;m=talk('beta',f);return actor(dine(f,t,1.12+.05*u,.42),'dadi_front',t,W*.56,PH*.42,.80*(1+.09*u),m,blink(i,(8,62)),tilt=key(t,(0,0),(.8,4),(1.9,-3),(3.2,2)),nod=key(t,(0,-1),(1.4,3),(2.6,-2)),turn=(key(t,(0,-3),(1.2,-6),(2.8,2)),0),brow=key(t,(0,2),(1.6,6),(3,4)),gaze=(key(t,(0,-3),(1.1,-3),(1.3,0),(1.9,0),(2.1,-3)),key(t,(1.1,0),(1.3,4),(1.9,4),(2.1,0))),hand=(0,-6*math.sin(t*2.6)),tint=(1.04,.98,.93))
def s_papa(f,t,d,i):
    u=t/d;K=3.05;m=talk('papa',f);k=ease((t-K)/.12);fr=dine(f,t,1.16+.05*u,.60);g=key(t,(0,0),(.5,-5),(1.1,-5),(1.25,1),(2.2,1),(2.35,-6));kw=dict(tilt=key(t,(0,0),(.6,-3),(1.4,1),(2.6,-3)),turn=(key(t,(0,0),(.5,-5),(1.3,2),(K,-7)),0),nod=key(t,(1.2,0),(1.7,4),(2.2,0)),brow=key(t,(0,0),(1,3),(2,0)),gaze=(g,1),tint=(1.25,1.18,1.12))
    if t<K: return actor(fr,'papa',t,W*.45,PH*.44,.82*(1+.08*u),m,blink(i,(40,74)),**kw)
    w=t-K;kw.update(tilt=-3*math.exp(-w*4),turn=(0,0),nod=5*ease(w/.8),gaze=(0,0));return actor(fr,'papa_away',t,W*.45-16*(1-math.exp(-w*7)),PH*.45,.82*(1+.08*u),m,0,**kw)
def bills_im():
    if 'bi' not in BAR:
        im=bg('bills')
        for q,l,c in G['bills']: im=warp_text(im,q,[(a,x,y,F2(int(z)),an) for a,x,y,z,an in l],tuple(c),(900,600),'mul',.9)
        BAR['bi']=im
    return BAR['bi']
def s_bills(f,t,d,i):
    u=t/d;bills_im();z=1.06+.24*u;fr=scene(None,z,.46+.10*u,.5,rot=-3+4*u,im=BAR['bi'],ops=[('loc',*G['flap'],70,50,3*math.sin(t*2.1),-4*max(0,math.sin(t*2.1)))]);x=W*(.5+.20*math.sin(t*1.25));return pool(fr,x,PH*.45,700,520,.30,1.25*flick(f))
def s_desk(f,t,d,i):
    u=t/d;ops=[('head',*G['pdhead'],1.6*n1(t)-2*ease((t-1)/1.5),0,2*math.sin(t*1.6)+5*ease((t-1.2)/1.2),355,665,70),('loc',515,133,34,12,0,-3*ease((t-1.8)/.5)),('breath',*G['pdchest'],3*math.sin(t*1.6)),('box',*G['pdpen'],24,3*math.sin(t*7)*(math.sin(t*1.7)>0),-5*abs(math.sin(t*8))*(math.sin(t*1.7)>0))];z=1.04+.13*u;fr=scene('papadesk',z,*G['pdfoc'],ops=ops)*1.35;x,y,_=pos('papadesk',G['pdlamp'],z,*G['pdfoc']);fr=glow(fr,x,y,420,'#F0B060',.30*flick(f)**3);return pool(fr,W*(.5+.06*math.sin(t*1.4)),PH*.42,820,560,.34,1.15*flick(f))
LIST=(('राशन','₹ 3,200'),('दवाई','₹ 1,450'),('बिजली','₹ 780'),('पिताजी का रिचार्ज','₹ 199'))
def s_note(f,t,d,i):
    K=EV['strike']-S['note'][0];e=lin(t,K-.1,K+.55)
    if 'no' not in BAR:
        ls=[]
        for j,(a,b) in enumerate(LIST): y=.17+j*.20;ls+=[(a,.10,y,F2(64),'lm'),(b,.90,y,F2(64),'rm')]
        BAR['no']=warp_text(bg('note'),G['page'],ls,(28,40,96),(900,760),'mul',.93)
    im=BAR['no'].copy();M=cv2.getPerspectiveTransform(np.float32([[0,0],[900,0],[900,760],[0,760]]),np.float32(G['page'])*2.2);P_=lambda x,y:cv2.perspectiveTransform(np.float32([[[x*900,y*760]]]),M)[0,0]
    def strike(y,e):
        n=max(2,int(40*e));pt=np.array([P_(.07+.86*k/40,y+.006*math.sin(k*.7)) for k in range(n)]);cv2.polylines(im,[np.int32(pt)],False,(30,24,150),11,cv2.LINE_AA);return pt[-1]/2.2
    for y in(.17,.57) : strike(y,1) if y==.57 else None
    tip=P_(.05,.72)/2.2
    if e>0: tip=strike(.77,e)
    z=1.12+.26*u if (u:=t/d) else 1.12;fc=G['nfoc'];fr=scene(None,z,*fc,im=im,rot=-2);hx_,hy_=key(t,(0,150),(K-.35,40),(K-.1,0),(K+.6,0),(K+1.3,90)),key(t,(0,130),(K-.35,26),(K-.1,0),(K+.6,0),(K+1.3,70));x,y,s=pos('note',(tip[0]+hx_,tip[1]+hy_),z,*fc,rot=-2);wob=3*math.sin(f*1.1)*(0<e<1);sh=sprite('penhand');fr=put(fr,sh*np.array([0,0,0,1],np.uint8),*G['pentip'],x+22,y+26,1.25,0,alpha=.35);fr=put(fr,sh,*G['pentip'],x+wob,y,1.25,1.5*math.sin(t*2),tint=(1,.95,.9))
    return pool(fr,W*.5,PH*.5,820,560,.34,1.15*flick(f))
def s_papa2(f,t,d,i):
    u=t/d;fr=dine(f,t,1.35+.10*u,.35,.45,6)*(.9-.3*u);long=1 if 62<=i<66 or 92<=i<96 else 2 if 66<=i<92 else 0;fr=actor(fr,'papa',t+3,W*.55,PH*.45,1.06*(1+.14*u),0,long or blink(i,(18,130)),tilt=key(t,(0,1),(2,-4),(4.5,3)),nod=key(t,(0,0),(2.1,9),(3.1,7),(4.5,2)),turn=(key(t,(0,5),(2,-3),(4.5,-5)),0),gaze=(key(t,(0,4),(1.2,-4),(3.2,-4),(3.6,3)),2),brow=key(t,(1.5,0),(2.3,-4),(3.6,4)),br=1.7,tint=(1.18,1.1,1.05));return pool(fr,W*.50,PH*.42,760,560,.36,1.12)
def s_almdark(f,t,d,i):
    K=EV['never']-S['almdark'][0];u=t/d;on=t<.55 or (1.45<t<1.53);b=t>K+1.4 and t<K+1.48;im=bg('almopen') if 0 else almo(f,0,'दादा' if 0 else 'सिम बंद','सेवा उपलब्ध नहीं');z=1.9+.75*u;fr=grade(scene(None,z,*G['afoc'],im=im,rot=-10+3*u),'cold')*1.9;x,y,s=pos('almopen',G['acen'],z,*G['afoc'],rot=-10+3*u);k=1 if on else .9 if b else 0;fr=fr*(.60+.40*k);scr=np.exp(-((xx-x)/(G['asz'][0]*s))**6-((yy-y)/(G['asz'][1]*s))**6)[:,:,None];fr=fr*(1-scr*(1-max(.35,k))*.75);fr=phone_light(fr,f,x,y,.26*k);hnd=W*(1.2-.0*u);return fog(fr,f,.30,'#3F5A70')
def s_sim(f,t,d,i):
    T_=f/FPS;K=1.35;R_=122.95-S['sim'][0];C_=123.52-S['sim'][0]
    if t>=C_:
        w=t-C_;a=ease((w-.18)/.35);fr=np.zeros((PH,W,3),np.float32)
        if 'ti' not in BAR: p=Image.new('L',(W,PH),0);ImageDraw.Draw(p).text((W/2,PH*.50),'दादा का नंबर',font=F1(230),fill=255,anchor='mm');BAR['ti']=np.asarray(p,np.float32)/255
        M=cv2.getRotationMatrix2D((W/2,PH/2),0,1.07-.05*a+.012*w);k=cv2.warpAffine(BAR['ti'],M,(W,PH))[:,:,None];return fr+cv2.GaussianBlur(k,(0,0),26)[:,:,None]*hx('#7A1512')*a*.9+k*hx('#DC2F26')*a
    if t<2.35:
        u=t/2.35;z=1.10+.16*u;q=ease((t-.1)/(K-.35));pu=ease((t-K+.12)/.14);out=0;hx0=(1-q)*150-44*pu+90*out;hy0=(1-q)*-85+16*pu-40*out+1.5*math.sin(t*9)*(q<1);fr=scene('simbg',z,*G['simfoc'],rot=1.5*u);x,y,s=pos('sim2',(700+hx0,180+hy0),z,*G['simfoc'],rot=1.5*u)
        fr=put(fr,sprite_raw('simhand'),700,180,x+14,y+22,s,1.5*u,k=2.2,tint=(0,0,0),alpha=.45);fr=put(fr,sprite_raw('simhand'),700,180,x,y,s,1.5*u-3*(1-q),[('loc',560,262,60,50,0,2*math.sin(t*6))],k=2.2);fr=grade(fr*np.array([1.12,.95,.80],np.float32),'night');x,y,s=pos('sim2',(408,282),z,*G['simfoc']);return phone_light(fr,f,x,y,.10+.45*ease((t-K-.15)/.2)*(.9+.1*math.sin(f*.5)))
    w=t-2.35;u=w/(C_-2.35);ring=t>=R_;fl=ease((t-R_)/.12)*(.85+.15*math.sin(f*.5)) if ring else 0;fr=scene('manroom',1.1+.15*u,.5,.5,blur=3)*(.50+.25*fl);fr=fog(fr,f,.22,'#5E87A8');sh=shake(f,3.5*ring);fr=man(fr,f,t,W*.52+sh[0],PH*(.50-.03*u)+sh[1],.74*(1+.34*u+.16*ring*ease((t-R_)/.2)),0,6*(not ring),nod2=0) if 0 else actor(fr,'man',t,W*.52+sh[0],PH*(.52-.05*u)+sh[1],.74*(1+.34*u+.16*ease((t-R_)/.2)),0,0,br=0,amp=.7,nod=key(w,(0,16),(1.7,0))-4*math.sin(t*3.3)*(not ring),turn=(key(w,(0,-4),(2,2)),0),bright=.85+.30*fl)
    fr=phone_light(fr,f,W*.42,PH*.58,.14+.40*fl);fr=grade(fr,'night');return spikes(fr,f,.45*ease((t-R_)/.1)) if ring else fr
SHF=dict(clock=s_clock,dial=s_dial,screen=s_screen,photo=s_photo,ph_listen=s_listen,bed_talk=s_bed,sleep=s_sleep,boy=s_boy,ear_ring=s_ear,mph=s_mph,suno=s_suno,man_breathe=s_breathe,khaana=s_khaana,nahi=s_nahi,dada_rise=s_rise,hall=s_hall,feet=s_feet,ringfg=s_ringfg,mkt=s_mkt,count=s_count,dada_call=s_dcall,chair=s_chair,almopen=s_almopen,dial2=s_dial2,almshut=s_almshut,smile=s_smile,almdead=s_almdead,dadi_ask=s_ask,papa=s_papa,bills=s_bills,papadesk=s_desk,note=s_note,papa2=s_papa2,almdark=s_almdark,sim=s_sim)
DIPS=[S['dada_rise'][0],S['dadi_ask'][0],S['almdark'][0]]
def frame(f):
    t=f/FPS;n=[k for k,(a,b) in S.items() if round(a*FPS)<=f<round(b*FPS) or (k=='sim' and f>=round(a*FPS))][0];a,b=S[n];i=f-round(a*FPS);title=n=='sim' and t>=123.52;fr=SHF[n](f,i/FPS,b-a,i);fr=fr if title else fr*VIG;fr=fr*(1+GR[f%6]*2.0)+GR[(f+3)%6]*(.10 if title else .30);d=ease(t/.5) if t<.5 else 1
    if t>TL['dur']-.45: d=lin(TL['dur']-t,0,.4)
    for c in DIPS:
        x=f-round(c*FPS)
        if -6<=x<7: d=min(d,abs(x+.5)/6.5)
    out=np.zeros((H,W,3),np.uint8);out[Y0:Y0+PH]=(fr*d).clip(0,1)*255+.5;return out
