import numpy as np, wave, json, sys
P=sys.argv[1]; SR=44100; DUR=90.5; N=int(SR*DUR)
rng=np.random.default_rng(3)
music=np.zeros((N,2)); sfx=np.zeros((N,2))
T=np.arange(N)/SR
def add(buf,t0,sig,pan=0.0,g=1.0):
    i=int(t0*SR); s=sig[:max(0,N-i)]
    if s.ndim==1: s=np.stack([s*(1-pan)**.5*np.sqrt(2)/2*1.41, s*(1+pan)**.5*np.sqrt(2)/2*1.41],1)
    buf[i:i+len(s)]+=s*g
def env(n,a,d):  # attack, exp decay
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-t/d); return e
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
    return y
def lpf(x,fc):  # fast vectorised one-pole via cumulative trick (approx with FFT filter)
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); H=1/np.sqrt(1+(f/fc)**4); return np.fft.irfft(X*H,len(x))
def bpf(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); H=((f>lo)&(f<hi)).astype(float); 
    from numpy import convolve
    return np.fft.irfft(X*H,len(x))
noise=lambda d: rng.standard_normal(int(d*SR))
def tone(f,d,partials=((1,1),),a=.005,dec=1.0,det=0):
    n=int(d*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for r,amp in partials: s+=amp*np.sin(2*np.pi*f*r*t+det*np.sin(2*np.pi*5*t))
    return s*env(n,a,dec)
def boom(d=3.0,f0=90,f1=32,g=1.0):
    n=int(d*SR); t=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-t*6); ph=2*np.pi*np.cumsum(f)/SR
    s=np.sin(ph)*env(n,.005,.9)+lpf(noise(d),200)*env(n,.002,.25)*.6
    return s*g
def whoosh(d=.45,g=.25):
    n=int(d*SR); t=np.arange(n)/SR; e=np.sin(np.pi*t/d)**2
    return lpf(noise(d),1800)*e*g
def pad(t0,t1,freqs,g=.05,cut=900):
    d=t1-t0; n=int(d*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs:
        for dt in (-.6,0,.6):
            ph=2*np.pi*(f+dt)*t+rng.random()*6
            s+=2*( (ph/(2*np.pi))%1 )-1
    s=lpf(s,cut); fade=np.minimum(1,np.minimum(t/1.2,(d-t)/1.2)); fade=np.clip(fade,0,1)
    add(music,t0,s*fade*g/len(freqs)/3*3)
def mbox(t0,notes,step=.48,g=.13,pan=0):
    for i,n in enumerate(notes):
        if n is None: continue
        f=440*2**((n-69)/12)
        add(music,t0+i*step,tone(f,2.2,((1,1),(2,.25),(3.01,.12),(5.4,.05)),a=.002,dec=.7)*g,pan=pan)
D2,A2,F2=38,45,41
hz=lambda m:440*2**((m-69)/12)
# ---------- cold open
drone_t1=18.3
n=int(drone_t1*SR); t=np.arange(n)/SR
dr=(np.sin(2*np.pi*hz(D2)*t)+.6*np.sin(2*np.pi*hz(A2)*t+1)+.3*np.sin(2*np.pi*hz(D2+12)*t))*(.6+.4*np.sin(2*np.pi*t/6))
dr*=np.minimum(1,t/1.5)
add(music,0,dr*.09)
pad(0,18.3,[hz(50),hz(53),hz(57)],g=.05,cut=700)
for tb in (0.35,4.6,9.4,13.45): add(music,tb,boom(3.0,g=.55))
# riser into black
d=1.1; nn=int(d*SR); tt=np.arange(nn)/SR; ris=lpf(noise(d),3000)*(tt/d)**2*.25+np.sin(2*np.pi*(200+800*(tt/d)**2)*tt)*(tt/d)**2*.05
add(music,17.2,ris)
# ---------- baby: music box lullaby (D minor)
mel=[74,77,81,79,77,76,74,None,72,74,76,77,76,74,None,None]
mbox(20.4,mel,step=.38,g=.12)
add(music,22.4,tone(hz(93),1.5,((1,1),(2.76,.4)),a=.001,dec=.4)*.08,pan=-.3)   # crown ting
# card boom
add(music,26.65,boom(4.0,70,28,g=.7))
# ---------- childhood underscore
chords=[(50,53,57),(46,50,53),(43,46,50),(45,49,52)]
t0=28.9; i=0
while t0<82.6:
    c=chords[i%4]; pad(t0,min(t0+4.6,82.9),[hz(x) for x in c],g=.045,cut=800); t0+=4; i+=1
n=int((82.6-28.9)*SR); t=np.arange(n)/SR
add(music,28.9,(np.sin(2*np.pi*hz(D2)*t)*.05)*np.minimum(1,t/2)*np.minimum(1,(t[-1]-t)/1.5))
mel2=[74,None,77,None,81,79,77,None,76,None,74,None,None,None,None,None]
for st in (44.4,58.0,68.3):
    mbox(st,mel2,step=.42,g=.07,pan=.2)
for k,(tt,m) in enumerate([(75.84,86),(76.89,89),(77.79,93),(78.6,98)]):
    add(music,tt,tone(hz(m),2.5,((1,1),(2.76,.35),(5.4,.1)),a=.001,dec=.9)*.11,pan=-.45+k*.3)
for m in (62,69,74,77,81): add(music,79.86,tone(hz(m),4,((1,1),(2,.2)),a=.01,dec=1.8)*.06)
add(music,83.1,boom(4.0,70,28,g=.65))
pad(85.6,90.5,[hz(50),hz(57),hz(62)],g=.05,cut=600)
add(music,85.9,boom(3.5,60,26,g=.4))
# ---------- SFX
for tc in (4.6,9.4,13.45,44.3,46.6,50.25,57.8,64.1,68.2,75.6): add(sfx,tc-.22,whoosh(.45,.22))
# fire crackle
d=4.05; n=int(d*SR); bed=lpf(noise(d),600)*.06
for k in range(90):
    i=int(rng.random()*(n-800)); c=rng.standard_normal(300)*np.exp(-np.arange(300)/40)*(.2+.4*rng.random()); bed[i:i+300]+=c
add(sfx,9.4,bed*np.minimum(1,np.arange(n)/SR/.2))
# tongs clank
cl=sum(np.sin(2*np.pi*f*np.arange(int(1.2*SR))/SR)*a for f,a in ((1240,1),(1987,.6),(3110,.4),(4520,.2)))*env(int(1.2*SR),.001,.18)
add(sfx,12.55,cl*.18,pan=.3)
# mirror shimmer
d=2.0; n=int(d*SR); tt=np.arange(n)/SR; sh=np.sin(2*np.pi*(1800+400*tt)*tt)*np.sin(np.pi*tt/d)**2*.03+lpf(noise(d),5000)*np.sin(np.pi*tt/d)**2*.015
add(sfx,15.6,sh)
# blocks tumble
for k,tk in enumerate((23.6,23.75,23.95,24.12,24.3)):
    kn=tone(320+80*k,.25,((1,1),(2.3,.5)),a=.001,dec=.05)+lpf(noise(.25),2500)*env(int(.25*SR),.001,.02)*.5
    add(sfx,tk,kn*.35,pan=.4)
# page flips
for tp in (29.4,30.9,33.6):
    d=.6; n=int(d*SR); tt=np.arange(n)/SR; e=np.sin(np.pi*np.clip(tt/d,0,1))**3
    add(sfx,tp,lpf(noise(d),4000)*e*.12,pan=.1)
# pencil scratch while sketching
d=1.3; n=int(d*SR); add(sfx,40.6,lpf(noise(d),6000)*(np.abs(np.sin(np.arange(n)/SR*18))**4)*.04)
# wind
d=2.6; n=int(d*SR); tt=np.arange(n)/SR; w=lpf(noise(d),500)*(.5+.5*np.sin(2*np.pi*tt*.7))*np.sin(np.pi*tt/d)*.18
add(sfx,44.2,w)
# lace pulls (cloth creak)
tp=53.14
while tp<57.3:
    d=.35; n=int(d*SR); tt=np.arange(n)/SR; cr=lpf(noise(d),1500)*np.sin(np.pi*tt/d)*.16 + np.sin(2*np.pi*(180+60*tt/d)*tt)*np.sin(np.pi*tt/d)*.03
    add(sfx,tp-.12,cr); tp+=2*np.pi/6.5
# comb strokes
tc=57.8
while tc<64.0:
    sp=6 if 60.2<tc<61.8 else 2.6; d=min(.3,.8/sp); n=int(d*SR); tt=np.arange(n)/SR
    add(sfx,tc,lpf(noise(d),7000)*np.sin(np.pi*tt/d)**2*.05,pan=-.2); tc+=1/sp
# footsteps (dance)
tf=64.2
while tf<68.1:
    add(sfx,tf,tone(110,.2,((1,1),(2.1,.3)),a=.001,dec=.04)*.25+lpf(noise(.2),1200)*env(int(.2*SR),.001,.03)*.2); tf+=.49
# apple: land, chop, slide
add(sfx,69.88,tone(140,.3,((1,1),(2.5,.3)),a=.001,dec=.06)*.4)
add(sfx,71.42,lpf(noise(.25),5000)*env(int(.25*SR),.001,.03)*.4+tone(900,.25,((1,1),(2.7,.4)),a=.001,dec=.05)*.15)
d=.6; n=int(d*SR); add(sfx,74.2,lpf(noise(d),2500)*np.sin(np.pi*np.arange(n)/n)*.07)
# thread shimmer
d=1.4; n=int(d*SR); tt=np.arange(n)/SR; add(sfx,79.86,np.sin(2*np.pi*(2400+900*tt)*tt)*np.sin(np.pi*tt/d)**2*.02)
def save(name,x):
    x=np.clip(x,-1,1); w=wave.open(f"{P}/audio/{name}.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
save('music',music); save('sfx',sfx*0.65)
print('peak',np.abs(music).max(),np.abs(sfx).max())
