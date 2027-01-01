import json,sys,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
TL=json.load(open('tl.json'));EV=TL['ev'];SP=TL['spans'];S={n:(a,b) for n,a,b in TL['shots']};D=TL['dur'];SR=48000;N=int(D*SR);rng=np.random.default_rng(1);t=np.arange(N)/SR
bt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
bp=lambda x,a,b,o=2:bt(x,[a,b],'band',o)
lp=lambda x,f,o=2:bt(x,f,'low',o)
hp=lambda x,f,o=2:bt(x,f,'high',o)
L=np.zeros(N);R=np.zeros(N)
def add(x,at,g=1,pan=0):
    i=int(at*SR);x=x[:max(0,N-i)]*g;L[i:i+len(x)]+=x*np.cos((pan+1)*np.pi/4)*1.414;R[i:i+len(x)]+=x*np.sin((pan+1)*np.pi/4)*1.414
nz=lambda s:rng.standard_normal(int(s*SR));tt=lambda s:np.arange(int(s*SR))/SR
env=lambda *p:np.interp(t,[a for a,_ in p],[b for _,b in p])
def mkir(s,d,f): x=lp(nz(s)*np.exp(-tt(s)*d),f);return x/np.sqrt((x**2).sum())
ROOM=mkir(1.2,6,3800);HALL=mkir(3.2,1.9,2600)
rev=lambda x,w,ir=ROOM:np.r_[x,np.zeros(len(ir)-1)]*(1-w)+fftconvolve(x,ir)*w
# ---- voice: untouched words, light polish; the stranger speaks through the phone
v,_=sf.read('vo_edit.wav');v=np.r_[v,np.zeros(max(0,N-len(v)))][:N];v=hp(v,70)
ph=np.tanh(bp(v,300,3800)*1.3)*1.05;m=env((0,0),(SP['nahi'][0]-.05,0),(SP['nahi'][0]-.02,1),(SP['nahi'][1]+.1,1),(SP['nahi'][1]+.15,0));h=env((0,0),(SP['haan'][0]-.06,0),(SP['haan'][0]-.02,1),(SP['haan'][1]+.1,1),(SP['haan'][1]+.15,0))
dry=v*(1-m)+ph*m*1.9;wet=fftconvolve(v*(1-h)*.06+ph*m*.5+v*h*.45,ROOM)[:N];V=dry+wet
act=np.sqrt(np.mean(V[np.abs(V)>.02]**2));V=V/act*.17
# ---- night bed
w=bp(nz(D),160,620)*(.55+.45*np.sin(2*np.pi*.09*t+1));w2=bp(nz(D),160,620)*(.55+.45*np.sin(2*np.pi*.11*t+2))
past=S['dada_rise'][0],S['chair'][0];we=env((0,0),(.5,1),(past[0]-.1,1),(past[0]+.3,.15),(past[1]-.1,.15),(past[1]+.4,1),(S['dadi_ask'][0],.5),(S['almdark'][0],1.1),(122.9,1.2),(124.4,0),(D,0));L+=w*we*.04;R+=w2*we*.04
dr=sum(a*np.sin(2*np.pi*f*t+.7*np.sin(2*np.pi*.06*t+i)) for i,(f,a) in enumerate([(36.7,1),(38.9,.6),(55,.55),(73.4,.35),(77.8,.25)]))
q=S['ear_ring'][0];de=env((0,0),(1.5,.6),(S['photo'][0],.75),(S['photo'][1],1.1),(S['photo'][1]+.5,.5),(S['boy'][0],.7),(q,1.0),(EV['ring0']-.25,1.3),(EV['ring0']-.1,0),(31.35,0),(31.5,1.2),(SP['suno'][0]-.1,.5),(S['man_breathe'][0],1.2),(SP['khaana'][0],.9),(S['nahi'][0],1.5),(SP['nahi'][0]-.1,.15),(SP['nahi'][0]+.45,1.9),(past[0]-.05,1.2),(past[0]+.6,.12),(past[1]-.3,.12),(past[1]+.4,.9),(S['almshut'][0],1.2),(S['smile'][0],.6),(EV['dead'],1.3),(S['dadi_ask'][0],.5),(S['bills'][0],.6),(EV['strike'],1.0),(S['almdark'][0],1.0),(EV['give'],1.2),(122.6,1.3),(122.9,0),(123.3,0),(123.35,2.2),(D-.4,.2),(D,0))
L+=dr*de*.045;R+=np.roll(dr,310)*de*.045
st=sum(np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*4.9*t+i))+.35*np.sin(4*np.pi*f*t) for i,f in enumerate([554,587,831,880,1245]))
se=env((0,0),(7.5,0),(11.2,.5),(11.5,0),(25,.0),(30,.8),(30.1,0),(31.6,0),(33,.45),(35.1,.1),(36.5,.3),(41.5,.9),(43.0,1.1),(43.1,0),(69.6,0),(75.6,.2),(79.4,.9),(79.7,0),(84,.1),(87,.55),(87.3,0),(112.6,.1),(121.4,.9),(122.75,1.2),(122.85,0),(D,0))
x=lp(st,2500);L+=x*se*.0062;R+=np.roll(x,800)*se*.0062
# ---- theme: a small broken music box (Dadi and Dada)
def box(f,s=2.6): x=tt(s);return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*d) for r,a,d in((1,1,1.7),(2.01,.35,3),(3.98,.22,6),(6.2,.08,11)))
def theme(at,notes,g,det=0,step=.52):
    for i,n in enumerate(notes):
        if n is not None: add(rev(box(440*2**((n+det*np.sin(i))/12)),.45,HALL),at+i*step,g,.25*(-1)**i)
MEL=[0,3,7,8,7,None,3,2,0,None,-4,-2,0]
theme(.4,MEL[:9],.030,.10);theme(S['bed_talk'][0]+.2,MEL,.034,.05);theme(past[0]+.5,[3,7,10,12,10,None,7,5,7,None,3,5,3,7,10,12,15,12,10,7,5,7,3,None,7,10,12,15,12,10,7,3],.040,0)
theme(S['chair'][0]+.6,MEL,.036,.22,.6);theme(S['smile'][0],MEL[:8],.034,.12);theme(S['papa2'][0]+.1,[0,3,7,8,None,7,3,2,0],.030,.18,.6)
pad=sum(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*.2*t+i))*a for i,(f,a) in enumerate([(130.8,.8),(155.6,.6),(196,.6),(261.6,.3)]))*env((0,0),(past[0],0),(past[0]+1,1),(past[1]-.6,1),(past[1]+.6,0),(D,0));L+=pad*.011;R+=np.roll(pad,500)*.011
# ---- hits
def boom(s=2.4,f0=72,f1=30): x=tt(s);return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-x*9))/SR)*np.exp(-x*2.3)+.25*lp(nz(s),300)*np.exp(-x*8)
def sting(s=2): x=tt(s);return lp(sum(np.sign(np.sin(2*np.pi*f*x*(1+.004*np.sin(40*x))))*.25 for f in(294,311,466,494,740)),3200)*np.exp(-x*2.4)
def swell(s): x=tt(s);return (bp(nz(s),300,4200)+.6*np.sin(2*np.pi*(110+60*(x/s)**2)*x))*(x/s)**3
def heart(a,b,g=.5,bpm=66,acc=0):
    k=a
    while k<b:
        for d,y in((0,1),(.2,.65)): z=tt(.3);add(np.sin(2*np.pi*50*z)*np.exp(-z*15),k+d,g*y)
        k+=60/bpm*(1-acc*(k-a)/(b-a))
# ---- phones: an old two-tone ring (own melody), buzz, keys, dial tones
def ring(s=1.25,far=0):
    z=tt(s);o=np.zeros_like(z);seq=[988,1319,1175,1568,1319,1175]
    for i in range(int(s/.1)): a=int(i*.1*SR);b=a+int(.088*SR);f=seq[i%6];y=z[:b-a];o[a:b]=(np.sign(np.sin(2*np.pi*f*y))*.5+np.sin(2*np.pi*f*y)*.5)*np.minimum(1,y/.004)*np.exp(-y*5)
    o=bp(o,500,5200);return lp(o,far) if far else o
def buzz(s=.9): z=tt(s);return (np.sign(np.sin(2*np.pi*158*z))*.35+.5*np.sin(2*np.pi*79*z)+.25*bp(nz(s),900,2600))*np.minimum(1,z/.03)*np.minimum(1,(s-z)/.05)*(.8+.2*np.sin(2*np.pi*23*z))
ringback=lambda s:np.minimum(1,tt(s)/.02)*np.minimum(1,(s-tt(s))/.02)*(np.sin(2*np.pi*400*tt(s))+np.sin(2*np.pi*425*tt(s)))*.5
click=lambda f=2600,d=120:bp(nz(.05),500,f*2)*np.exp(-tt(.05)*d)
def key(at,f1,f2,g=.05): z=tt(.13);add((np.sin(2*np.pi*f1*z)+np.sin(2*np.pi*f2*z))*np.minimum(1,(.13-z)/.01),at,g);add(click(),at,.35)
def breath(s,inn): z=tt(s);e=np.sin(np.pi*(z/s)**(.75 if inn else 1.2))**1.5;y=bp(nz(s),700 if inn else 380,3600 if inn else 2100);return y*e*(1+.15*np.sin(2*np.pi*13*z))
def breaths(a,b,g,per=1.9):
    k=a
    while k<b-.6: add(rev(breath(.75,1),.2),k,g,-.15);add(rev(breath(.95,0),.2),k+.85,g*1.15,.1);k+=per
# ---- clock ticks in the bedroom scenes
for a,b,g in((0,2.77,.16),(11.35,16,.06),(22.8,30,.10),(31.5,35.2,.07),(79.6,83.5,.05)):
    for i,k in enumerate(np.arange(a+.1,b,.5)): z=tt(.06);add(rev(bp(nz(.06),1500,4800)*np.exp(-z*130)+.5*np.sin(2*np.pi*(820 if i%2 else 980)*z)*np.exp(-z*90),.25),k,g*(1 if i%2 else .75),-.35)
add(rev(boom(),.3),.1,.4)
# every beep sits exactly on a key press seen in phonecu.py (9 8 0 0 5, then the green call key)
DT={'9':(852,1477),'8':(852,1336),'0':(941,1336),'5':(770,1336),'4':(770,1209)};a=S['dial'][0];[key(a+x,*DT[k]) for x,k in((.45,'9'),(.90,'8'),(1.32,'0'),(1.66,'0'),(2.12,'5'))];add(click(1500,70),S['screen'][0]+.42,.8)
a=S['dial2'][0];[key(a+x,*DT[k]) for x,k in((.40,'0'),(.74,'0'),(1.18,'4'))];add(click(1500,70),a+1.86,.8)
add(ringback(.9),S['screen'][0]+.95,.03)
# photo: low swell, a whisper of breath behind it
add(rev(swell(3.2),.3,HALL),S['photo'][0]+.8,.085);add(rev(boom(),.3,HALL),S['photo'][1]-.15,.45);breaths(S['photo'][0]+1.6,S['photo'][1],.05,2.2)
for i,f in enumerate((950,1400,1800)): z=tt(.33);add(bp(np.sin(2*np.pi*f*z)*np.minimum(1,(.33-z)/.01),400,3000),EV['sit']+i*.34,.040)
b=bp(nz(1.9),500,2600)*(.5+.5*np.sign(np.sin(2*np.pi*4.3*tt(1.9))))*.4;add(b,EV['rec']+.1,.018)
add(rev(click(1500,70),.2),S['sleep'][0]+.25,.9);add(rev(bp(nz(.5),200,1400)*np.sin(np.pi*tt(.5)/.5),.3),S['sleep'][0]+.9,.10)
add(rev(swell(4.4),.3,HALL),EV['ring0']-4.6,.10)
# THE RING: silence, one ring, click, hit
add(rev(ring(1.1),.18),EV['ring0'],.19);add(buzz(1.05),EV['ring0'],.07);add(click(3200,60),EV['ring0']+1.12,1.1);add(rev(boom(),.25),EV['ring0']+1.16,.95);add(rev(sting(),.4,HALL),EV['ring0']+1.16,.15)
# stranger breathing, khaana, long silence, 'nahi'
breaths(34.9,35.3,.10);breaths(S['man_breathe'][0]+.05,S['man_breathe'][1]+.1,.46,1.75);breaths(SP['khaana'][1]+.02,SP['nahi'][0]-.45,.28,1.5);heart(36.6,42.4,.38,62,.2);add(rev(boom(),.3,HALL),SP['nahi'][1]+.22,.75);add(rev(sting(),.5,HALL),SP['nahi'][1]+.22,.10)
# warm past: cane, slippers, chair creak, four rings, bazaar
def creak(s,f,g=1): z=tt(s);fr=f*(1+.3*np.sin(2*np.pi*.55*z)+.1*np.sin(2*np.pi*1.7*z));p=2*np.pi*np.cumsum(fr)/SR;pu=(np.sin(p*.055)>.2)*1.;return bp(pu*np.sin(p)+.4*pu*np.sin(2.3*p)+.1*nz(s),200,3000)*np.sin(np.pi*z/s)*g
add(rev(creak(1.5,330),.2),S['dada_rise'][0]+.3,.05,-.3)
ca=S['ringfg'][0]-0.0
for i in range(4): add(rev(ring(.62,2600 if i<2 else 4200),.35),EV['c1']-2.2+i*.98,(.022,.027,.032,.036)[i],.5)
step=lambda k,g=.20:add(rev(lp(nz(.18),900)*np.exp(-tt(.18)*22)+.25*hp(nz(.18),1800)*np.exp(-tt(.18)*30)*.3,.3),k,g,-.15)
cane=lambda k,g=.16:add(rev(np.sin(2*np.pi*190*tt(.1))*np.exp(-tt(.1)*50)+.3*np.sin(2*np.pi*640*tt(.1))*np.exp(-tt(.1)*90),.35),k,g,.1)
# one sound for every foot that really lands in the drawings (24 a second)
step(S['dada_rise'][0]+.56+32/25,.16);cane(S['dada_rise'][0]+.56+36/25)
for k in(.08,35/24,75/24): step(S['hall'][0]+k)
for k in(.30,44/24): cane(S['hall'][0]+k)
for k in(31/24,46/24): step(S['feet'][0]+k,.30)
for k in(7/13.2,21/13.2,35/13.2): step(S['ringfg'][0]+k,.22);cane(S['ringfg'][0]+k+.12,.14)
for k in(.12,49/24-.3): cane(S['feet'][0]+k,.2)
cr=S['mkt'][0],S['dada_call'][0];c=bp(nz(D),250,1700)*(.6+.4*np.abs(np.sin(2*np.pi*2.7*t)*np.sin(2*np.pi*.73*t+1)))+.6*bp(nz(D),500,900)*(np.abs(np.sin(2*np.pi*3.9*t+2))**2);ce=env((0,0),(cr[0]-.1,0),(cr[0]+.25,1),(cr[1]-.1,1),(cr[1]+.2,0),(D,0));L+=c*ce*.022;R+=np.roll(c,4000)*ce*.022
for i,k in enumerate((cr[0]+.5,cr[0]+1.1,cr[0]+2.9)): z=tt(.7);add(rev(sum(np.sin(2*np.pi*f*z)*np.exp(-z*7) for f in(2100,3230,4410)),.2),k,.012,.6)
for i in range(4): add(ringback(.5),EV[f'f{i+1}']-.05,.030);add(rev(box(523*(1,1.19,1.335,1.5)[i],.9),.3),EV[f'f{i+1}'],.05)
# the empty chair rocks; cupboard
add(rev(swell(1.2),.3),S['chair'][0]-.75,.07);add(rev(boom(),.4,HALL),S['chair'][0]+.45,.4)
add(rev(bp(nz(.7),300,2200)*np.sin(np.pi*tt(.7)/.7),.3),S['chair'][0]+.8,.06,.1)      # saree as she bends, hand on the armrest
add(rev(creak(.7,300),.35,HALL),S['chair'][0]+1.95,.05,-.3);add(click(1900,80),S['chair'][0]+4.85,.5)
add(rev(creak(1.3,410),.35,HALL),S['almopen'][0]+.02,.05,.2)
for i in range(4): k=EV['almring']-1.1+i*.92;add(rev(lp(buzz(.62),520),.3),k,.26);add(rev(ring(.6,1100),.45),k,.075)
add(click(1800,70),EV['cutk']+.55,.5)
add(rev(boom(),.4,HALL),EV['dead'],.5);breaths(EV['dead']-.6,S['dadi_ask'][0]+.2,.12,2.1)
# papa: paper, pen strike
bz=(np.sin(2*np.pi*100*t)+.5*np.sign(np.sin(2*np.pi*100*t))*.3+.4*np.sin(2*np.pi*300*t))*env((0,0),(S['dadi_ask'][0]-.05,0),(S['dadi_ask'][0]+.1,1),(S['almdark'][0]-.1,1),(S['almdark'][0],0),(D,0));L+=bz*.0032;R+=bz*.0032
for k in(.25,.9,2.2,3.6): add(rev(hp(nz(.28),1400)*np.sin(np.pi*tt(.28)/.28)*(.4+.6*rng.random(int(.28*SR))),.15),S['bills'][0]+k,.035,rng.uniform(-.4,.4))
for k,s in((.55,.16),(.8,.13)): add(bp(nz(s),1700,6500)*np.sin(np.pi*tt(s)/s),S['note'][0]+k,.07)
z=tt(.75);add(rev(bp(nz(.75),1300,6000)*np.sin(np.pi*z/.75)**.6,.15),EV['strike']-.1,.15);add(rev(boom(),.3),EV['strike']+.62,.6)
# finale: dead cupboard, SIM click, one ring, pick-up, cut to black
add(rev(creak(1.8,300),.4,HALL),S['almdark'][0]+.6,.07);heart(S['almdark'][0]+1,121.9,.36,58,.45);add(rev(swell(7.2),.3,HALL),115.5,.11)
add(click(4200,90),S['sim'][0]+1.35,1.0);add(click(2600,70),S['sim'][0]+1.5,.7);breaths(S['sim'][0]+2.2,121.6,.13,1.8)
add(rev(ring(.55),.15),122.95,.20);add(buzz(.5),122.95,.07);add(click(3200,60),123.5,1.2);add(rev(boom(3),.3,HALL),123.53,1.1);add(rev(sting(2.2),.5,HALL),123.53,.17)
# ---- duck and sum
e=np.clip(np.sqrt(np.maximum(lp(np.abs(V),6),0))/.34,0,1);du=(1-.74*e)*env((0,1),(SP['nahi'][0]-.45,1),(SP['nahi'][0]-.18,.06),(SP['nahi'][1]+.12,.06),(SP['nahi'][1]+.22,1),(D,1));M=np.stack([L*du+V,R*du+V],1);M*=np.minimum(1,(D-t)/.5)[:,None]
sf.write('premix.wav',M*.9/np.abs(M).max(),SR);sf.write('voice.wav',V,SR)
g=json.loads('{'+subprocess.run(['ffmpeg','-i','premix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr.rsplit('{',1)[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','premix.wav','-af',f"volume={-14-float(g['input_i'])}dB,alimiter=limit=0.8:attack=3:release=60:level=false:latency=true,aresample=48000",'mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-420:];print([l.strip() for l in r.split('\n') if 'I:' in l or 'Peak:' in l or 'LRA:' in l])
# clarity check in the speech band, sentence by sentence
o,_=sf.read('mix.wav');o=o.mean(1)[:N];s_=butter(4,[250,5000],'band',fs=SR,output='sos');o=sosfilt(s_,o);y=sosfilt(s_,V)[:len(o)];d=lambda x:10*np.log10((x**2).mean()+1e-12);low=[]
for a in np.arange(0,D-1,1.0):
    q=slice(int(a*SR),int((a+1)*SR))
    if d(y[q])<-34: continue
    h=np.dot(o[q],y[q])/np.dot(y[q],y[q]);G=d(y[q]*h)-d(o[q]-h*y[q]);G<9 and low.append((round(a),round(G,1)))
print('seconds where voice is under 9 dB clear:',low)
