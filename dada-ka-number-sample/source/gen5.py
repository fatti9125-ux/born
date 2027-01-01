# gen5.py BASE jobs.json : like gen.py, plus saved latents and edits: from=<name>, k=start step, box=[[x0,y0,x1,y1,..]] in px (only that area is redrawn)
import sys,json,time,os,gc
import numpy as np, openvino as ov, openvino_tokenizers
from PIL import Image
B=sys.argv[1]; jobs=[j for j in json.load(open(sys.argv[2])) if not os.path.exists(f"{B}/img/{j['n']}.png")]
c=ov.Core(); cfg={'PERFORMANCE_HINT':'LATENCY','INFERENCE_PRECISION_HINT':'bf16'}
def log(*a): print(*a,flush=True)
t=time.time(); tok=c.compile_model(B+'/zit/tokenizer/openvino_tokenizer.xml','CPU'); m=c.read_model(B+'/zit/text_encoder/openvino_model.xml')
keep=[o for o in m.outputs if 'hidden_states.35' in o.get_names()][0]; m=ov.Model([keep.get_node().input_value(0)],m.get_parameters()); te=c.compile_model(m,'CPU',cfg); E={}
for j in jobs:
    ids=tok([f"<|im_start|>user\n{j['p']}<|im_end|>\n<|im_start|>assistant\n"])['input_ids']; E[j['n']]=te([ids,np.ones_like(ids)])[0].copy()
del te,m; gc.collect(); log('text',round(time.time()-t,1)); t=time.time()
tr=c.compile_model(B+'/zit/transformer/openvino_model.xml','CPU',cfg); vae=c.compile_model(B+'/zit/vae_decoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'f32'}); log('load',round(time.time()-t,1))
for j in jobs:
    t=time.time(); n=j.get('s',6); s=np.linspace(1,0,n+1); s=3*s/(1+2*s); base=None
    if 'from' in j: base=np.load(f"{B}/lat/{j['from']}.npy"); h,w=base.shape[-2:]
    else: h,w=j['h']//8,j['w']//8
    eps=np.random.default_rng(j.get('seed',7)).standard_normal((1,16,1,h,w)).astype(np.float32); k0=j.get('k',0); M=None
    if base is not None and 'box' in j:
        yy,xx=np.mgrid[0:h,0:w]; M=np.zeros((h,w),np.float32)
        for x0,y0,x1,y1 in j['box']: M=np.maximum(M,((xx*8+4>x0)&(xx*8+4<x1)&(yy*8+4>y0)&(yy*8+4<y1)).astype(np.float32))
    x=eps if base is None else (s[k0]*eps+(1-s[k0])*base).astype(np.float32)
    for i in range(k0,n):
        v=-tr({'hidden_states':x,'timestep':np.array([1-s[i]],np.float32),'encoder_hidden_states':E[j['n']]})[0].reshape(x.shape); x=x+np.float32(s[i+1]-s[i])*v
        if M is not None: x=(x*M+(s[i+1]*eps+(1-s[i+1])*base)*(1-M)).astype(np.float32)
    np.save(f"{B}/lat/{j['n']}.npy",x); im=vae(x[:,:,0]/0.3611+0.1159)[0][0].transpose(1,2,0); o=f"{B}/img/{j['n']}.png"
    Image.fromarray(((im/2+.5).clip(0,1)*255).round().astype(np.uint8)).save(o+'.t.png'); os.rename(o+'.t.png',o); log(j['n'],'done',round(time.time()-t,1))
