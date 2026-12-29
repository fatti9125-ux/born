# voices.py BASE : Kokoro lines; R<1 deepens a voice (generated faster, played back slower)
import json,sys,soundfile as sf
from kokoro_onnx import Kokoro
B=sys.argv[1];k=Kokoro(B+'/kokoro/onnx/model.onnx',B+'/voices.bin')
C={'nar':('hm_omega',1.0,.88,'deep'),'wom':('hf_alpha',.85,1,'hf_alpha'),'dev':('hm_psi',1.08,1,'hm_psi'),'sta':('hm_psi',1.08,.82,'station')}
for n,c,t in json.load(open(B+'/lines.json')):
    if len(sys.argv)>2 and n not in sys.argv[2:]: continue
    v,s,R,o=C[c];a,sr=k.create(t,voice=v,speed=s/R,lang='hi');sf.write(f'{B}/vo/{n}_{o}.wav',a,int(sr*R));print(n,o,round(len(a)/sr/R,2))
