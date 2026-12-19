import json, sys, wave, subprocess
P=sys.argv[1]
lines=json.load(open(P+'/lines.json'))
for i,(k,t) in enumerate(lines):
    out=f"{P}/vo/{i:02d}_{k}.wav"
    subprocess.run(["piper","-m",P+"/voice/en_US-ryan-high.onnx","--length-scale","1.08","--sentence-silence","0.35","-f",out],input=t.encode(),check=True,capture_output=True)
    w=wave.open(out); print(k, round(w.getnframes()/w.getframerate(),2), len(t.split()))
