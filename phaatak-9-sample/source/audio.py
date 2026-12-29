import json,sys,numpy as np,soundfile as sf,subprocess,librosa
from scipy.signal import butter,sosfilt,fftconvolve
B=sys.argv[1];T=json.load(open(B+'/timeline.json'));SR=48000;N=int(T['dur']*SR);rng=np.random.default_rng(1);t=np.arange(N)/SR
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
db=lambda d:10**(d/20)
L=np.zeros(N);R=np.zeros(N)
def add(x,at,g=1,pan=0):
    i=int(at*SR);x=x[:max(0,N-i)]*g;L[i:i+len(x)]+=x*np.cos((pan+1)*np.pi/4)*1.414;R[i:i+len(x)]+=x*np.sin((pan+1)*np.pi/4)*1.414
nz=lambda s:rng.standard_normal(int(s*SR))
tt=lambda s:np.arange(int(s*SR))/SR
def env(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
ir=nz(1.6)*np.exp(-tt(1.6)*4.2);ir=lp(ir,3500);ir/=np.sqrt((ir**2).sum())
rev=lambda x,w:np.r_[x,np.zeros(len(ir)-1)]*(1-w)+fftconvolve(x,ir)*w
# voices
V=np.zeros(N+SR*4);spans={};phon={}
for k,(v,at) in T['vo'].items():
    x,sr=sf.read(f'{B}/vo/{k}_{v}.wav');x=librosa.resample(x.astype(float),orig_sr=sr,target_sr=SR);x,_=librosa.effects.trim(x,top_db=38)
    x=hp(x,75);x/=np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2));x=np.tanh(x*.9)/.9
    if k=='s1': x=np.tanh(bp(x,380,3000,4)*1.6)*.8;x+=bp(nz(len(x)/SR+1)[:len(x)],500,3000)*.03;x*=2.0;w=0
    elif k[0]=='w': x=x*.9;w=.32
    elif k=='d1': w=.12
    else: w=.07;x=x+.25*lp(x,180)
    y=rev(x,w) if w else x
    i=int(at*SR);V[i:i+len(y)]+=y[:len(V)-i];spans[k]=[at,round(at+len(x)/SR,2)]
    hopn=SR//30;n=len(x)//hopn;e=np.sqrt(np.mean(x[:n*hopn].reshape(n,hopn)**2,1));Z=np.abs(np.fft.rfft(x[:n*hopn].reshape(n,hopn),axis=1));f=np.fft.rfftfreq(hopn,1/SR);c=(Z*f)[:,(f>200)&(f<5000)].sum(1)/(Z[:,(f>200)&(f<5000)].sum(1)+1e-9)
    phon[k]=dict(at=at,e=e.round(3).tolist(),c=c.round(0).tolist())
V=V[:N];json.dump(dict(spans=spans,phon=phon),open(B+'/voice.json','w'));print(spans)
# beds
w1=bp(nz(T['dur']),180,700)*(.55+.45*np.sin(2*np.pi*.11*t+1))+.35*bp(nz(T['dur']),700,1400)*(.5+.5*np.sin(2*np.pi*.19*t))
w2=bp(nz(T['dur']),180,700)*(.55+.45*np.sin(2*np.pi*.13*t+2))
we=env([(0,0),(.6,1),(3.9,1),(4.1,.35),(29.2,.35),(29.4,.08),(31,.08),(31.1,.4),(36.4,.4),(36.6,.6),(39,.6),(40,0)])
L+=w1*we*.055;R+=w2*we*.055
dr=sum(a*np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*.07*t+i)) for i,(f,a) in enumerate([(41.2,1),(43.6,.6),(61.7,.5),(82.4,.35),(87.3,.22)]))
de=env([(0,0),(1,.6),(11.4,.75),(11.6,.12),(12.9,.12),(13,.9),(24,.8),(26.6,.75),(28.6,.8),(29.25,1.9),(29.35,0),(31,0),(31.1,1.4),(33,.9),(36.2,1.4),(36.5,.7),(39,.5),(40,0)])
L+=dr*de*.055;R+=np.roll(dr,300)*de*.055
# thin dissonant strings
st=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*5.1*t+i)*.12)+.4*np.sin(4*np.pi*f*t) for i,f in enumerate([587,622,880,932]))
se=env([(0,0),(13.4,0),(17,.5),(20,.2),(24,.2),(28.4,.3),(29.2,1.3),(29.3,0),(31,0),(32.8,1.1),(33.2,.3),(35.4,.45),(36.3,1.3),(36.5,0),(40,0)])
s=lp(st,2600);L+=s*se*.0085;R+=np.roll(s,700)*se*.0085
# crickets outside
for f,p in((4300,-.6),(4750,.6)):
    c=np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*17*t)>.2)*(np.sin(2*np.pi*(.9 if p<0 else .7)*t+p)>.1);add(lp(c,6000)*env([(0,0),(.5,1),(3.9,1),(4,.25),(11.5,.25),(11.6,0),(36.8,0),(38,.5),(40,0)]),0,.006,p)
def boom(s=2.2,f0=70,f1=32): x=tt(s);return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-x*9))/SR)*np.exp(-x*2.6)+.25*lp(nz(s),300)*np.exp(-x*8)
def sting(s=1.8): x=tt(s);return sum(np.sign(np.sin(2*np.pi*f*x*(1+.004*np.sin(40*x))))*.25 for f in(311,330,466,494,740))*np.exp(-x*2.8)
def riser(s): x=tt(s);return bp(nz(s),500,5000)*(x/s)**3
def knock(): x=tt(.4);return (np.sin(2*np.pi*92*x)*np.exp(-x*22)+.6*np.sin(2*np.pi*233*x)*np.exp(-x*38)+.5*bp(nz(.4),500,2500)*np.exp(-x*90))
add(rev(boom(),.3),.15,.35)
for k in T['knocks']: add(rev(knock(),.25),k,.75,.2)
add(rev(boom(),.2),T['pop'],.55);add(rev(lp(sting(),3000),.4),T['pop'],.16)
# cabin clock ticks
for i,k in enumerate(np.arange(4.1,11.5,.5)): x=tt(.05);add(bp(nz(.05),1800,5200)*np.exp(-x*140),k,.10 if i%2 else .07,-.4)
# phone lift, dial clicks, ring tone
add(bp(nz(.12),600,3500)*np.exp(-tt(.12)*45),17.75,.5,.2)
for i in range(14): add(bp(nz(.02),900,4000)*np.exp(-tt(.02)*160),18.35+i*.09+(i>6)*.35,.22,.2)
line=(np.sin(2*np.pi*50*t)+.5*np.sin(2*np.pi*150*t)+.6*bp(nz(T['dur']),800,3000))*((t>24.2)&(t<29.3));add(line,0,.012)
add(bp(nz(.05),700,5000)*np.exp(-tt(.05)*90),29.3,.7)
# heartbeat in the silence
for k in(29.75,30.45,31.1,31.7,32.25): 
    for d,g in((0,1),(.19,.7)): x=tt(.3);add(np.sin(2*np.pi*52*x)*np.exp(-x*16),k+d,.55*g)
add(rev(boom(1.6),.2),24.2,.4);add(rev(boom(),.25),26.62,.25);add(rev(lp(sting(1.4),1800),.5),26.62,.09)
add(riser(1.0),31.0,.16);add(rev(boom(2.4,85,30),.2),32.0,.8);add(rev(sting(),.35),32.0,.2)
# train
def horn(s): x=tt(s);e=np.minimum(1,x/.08)*np.minimum(1,(s-x)/.25);return lp(sum(np.sign(np.sin(2*np.pi*f*x))*.3+np.sin(2*np.pi*f*x)*.5 for f in(311,370,440)),2200)*e
add(rev(lp(horn(1.3),900),.6),33.2,.05,-.3);add(rev(horn(.75),.2),35.95,.16)
rum=lp(nz(T['dur']),170,4)*env([(0,0),(32.9,0),(35.6,.5),(36.3,1.5),(36.6,1),(38.4,.12),(40,0)]);add(rum,0,.42)
for i,k in enumerate(np.arange(34.2,39.2,.31)):
    for d in(0,.09): add(bp(nz(.09),200,1800)*np.exp(-tt(.09)*50),k+d,.17*np.interp(k,[34.2,36.3,36.7,39.2],[.12,1,.22,.04]),.3-.1*(i%5))
x=tt(1.9);cr=sum(np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*.6*x)+.02*rng.standard_normal(len(x)).cumsum()/200))/SR)*a for f,a in((410,.5),(833,.35),(1270,.2)))*(np.sin(2*np.pi*11*x)**2)*np.sin(np.pi*x/1.9);add(rev(cr,.3),36.75,.035,.3)
add(rev(boom(3),.3),38.55,.28)
# duck + sum
e=np.sqrt(np.maximum(lp(np.abs(V),6),0));e=np.clip(e/.6,0,1);duck=1-(.42+.30*np.interp(t,[0,24.2,24.4,28.6,28.9,32.8,33,40],[0,0,1,1,0,0,1,1]))*e
M=np.stack([L*duck+V*.17,R*duck+V*.17],1);M*=np.minimum(1,(T['dur']-t)/.35)[:,None]
sf.write(B+'/premix.wav',M*.9/np.abs(M).max(),SR)
g=json.loads('{'+subprocess.run(['ffmpeg','-i',B+'/premix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr.rsplit('{',1)[1])
sf.write(B+'/voice.wav',V*.17,SR)
gain=-14-float(g['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i',B+'/premix.wav','-af',f"volume={gain}dB,alimiter=limit=0.8:attack=3:release=60:level=false:latency=true,aresample=48000",B+'/mix.wav'],check=True)
print(g['input_i'],subprocess.run(['ffmpeg','-i',B+'/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-420:])
