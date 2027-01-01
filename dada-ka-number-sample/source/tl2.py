import json,numpy as np,soundfile as sf
LEAD=.35;ED=[(11.15,-.2),(30.05,1.55),(40.4,.8),(51.8,-.2),(78.85,-.2),(85.2,-.25),(88.85,-.25),(93.15,-.25)];END=121.47
def T(s): return round(LEAD+s+sum(d for a,d in ED if s>=a),3)
# shots: name, source-time start
SH=[('clock',0),('dial',2.42),('screen',4.95),('photo',6.9),('ph_listen',11.0),('bed_talk',15.95),('sleep',22.62),('boy',24.92),('ear_ring',27.74),('mph',30.75),('suno',33.55),('man_breathe',34.72),('khaana',38.3),('nahi',40.2),
('dada_rise',41.4),('hall',43.66),('feet',46.9),('ringfg',48.8),('mkt',51.7),('count',55.85),('dada_call',58.2),('chair',61.55),('almopen',67.4),('dial2',70.75),('almshut',73.25),('smile',77.3),('almdead',81.5),('dadi_ask',85.1),('papa',88.8),('bills',93.2),('papadesk',98.4),('note',101.95),('papa2',106.15),('almdark',111.3),('sim',116.9)]
V,sr=sf.read('vo48.wav');cut=[0]+[a for a,_ in ED]+[END];N=int((T(END-1e-6)+2.35)*sr);o=np.zeros(N)
for a,b in zip(cut[:-1],cut[1:]):
    d=[x for x in ED if x[0]==a];a2=a-min(0,d[0][1]) if d else a     # negative edit = skip that much silence after the cut
    seg=V[int(a2*sr):int(b*sr)].copy();f=240;seg[:f]*=np.linspace(0,1,f);seg[-f:]*=np.linspace(1,0,f);i=int((T(a)- (d[0][1] if d and d[0][1]<0 else 0))*sr)
    o[i:i+len(seg)]+=seg
sf.write('vo_edit.wav',o,sr);dur=round(N/sr*30)/30
st=[[n,T(t) if t else 0] for n,t in SH];st=[[n,a,(st[i+1][1] if i+1<len(st) else dur)] for i,(n,a) in enumerate(st)]
sp={k:[T(a),T(b)] for k,(a,b) in dict(suno=(33.9,34.8),khaana=(38.8,40.15),nahi=(40.68,41.2),haan=(60.75,61.55),beta=(85.5,88.6),papa=(89.1,92.95)).items()}
h=sr//30;n=len(o)//h;x=o[:n*h].reshape(n,h);e=np.sqrt((x**2).mean(1));Z=np.abs(np.fft.rfft(x,axis=1));f=np.fft.rfftfreq(h,1/sr);m=(f>200)&(f<5000);c=(Z*f)[:,m].sum(1)/(Z[:,m].sum(1)+1e-9);ref=np.sqrt((o[np.abs(o)>.02]**2).mean())
ev={k:T(v) for k,v in dict(baji=29.95,ek=29.95,lift=32.2,c1=47.34,f1=55.92,f2=56.5,f3=56.94,f4=57.65,almring=74.9,cutk=78.2,dead=83.9,strike=104.95,never=114.2,give=119.3,end=121.45,sit=12.5,rec=13.8).items()}
ev['ring0']=round(T(30.049)+.12,3)
json.dump(dict(dur=dur,shots=st,spans=sp,ev=ev,e=(e/ref).round(3).tolist(),c=c.round(0).tolist()),open('tl.json','w'));print(dur);[print(f'{a:7.2f} {b-a:5.2f} {n}') for n,a,b in st];print(sp,ev)
