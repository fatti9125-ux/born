import json, wave, subprocess, re, glob, os, sys
P=sys.argv[1]
lines=json.load(open(P+'/lines.json'))
gap={'s1':.6,'s2':.35,'s2b':.7,'s3':.9,'s4':.5,'s5':.9,'s6':.8,'s7':.4,'s7b':.35,'s7c':.35,'s7d':3.8,'s8':.5,'s8b':.7,'s9':.8,'s10':.4,'s10b':.8,'s11':.5,'s11b':.8,'s12':.8,'s13':.8,'s14':.5,'s14b':.8,'s15':.6,'s15b':1.9}
t=0.4; tl=[]
for i,(k,txt) in enumerate(lines):
    f=f"{P}/vo/{i:02d}_{k}.wav"; w=wave.open(f); d=w.getnframes()/w.getframerate()
    out=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","silencedetect=n=-35dB:d=0.2","-f","null","-"],capture_output=True,text=True).stderr
    ends=[float(x) for x in re.findall(r"silence_end: ([0-9.]+)",out)]
    subs=[round(t+e,2) for e in ends if 0.1<e<d-0.15]
    tl.append(dict(k=k,file=os.path.basename(f),start=round(t,2),end=round(t+d,2),subs=subs,text=txt))
    t+=d+gap[k]
json.dump(tl,open(P+'/timeline.json','w'),indent=0)
for x in tl: print(x['k'],x['start'],x['end'],x['subs'])
print("total",round(t,2))
