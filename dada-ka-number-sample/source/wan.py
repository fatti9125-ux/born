# wan.py jobs.json : image (+ optional last image) + action text -> real moving frames.  4-step distilled Wan2.2 TI2V 5B on CPU (bf16 AMX)
import sys,json,os,time,torch,numpy as np,cv2
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import WanTransformer3DModel,AutoencoderKLWan
J=[j for j in json.load(open(sys.argv[1])) if not os.path.exists(f"lat/{j['n']}.pt")]
L=lambda *a:print(*a,flush=True);bf=torch.bfloat16;t=time.time()
vae=AutoencoderKLWan.from_pretrained('wan/vae',torch_dtype=torch.float32).eval();mu=torch.tensor(vae.config.latents_mean).view(1,-1,1,1,1);sd=torch.tensor(vae.config.latents_std).view(1,-1,1,1,1)
def enc(p,w,h):
    im=cv2.imread(p)[:,:,::-1];s=max(w/im.shape[1],h/im.shape[0]);im=cv2.resize(im,(round(im.shape[1]*s),round(im.shape[0]*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);y,x=(im.shape[0]-h)//2,(im.shape[1]-w)//2;im=im[y:y+h,x:x+w]
    v=torch.from_numpy(im.copy()).float().permute(2,0,1)[None,:,None]/127.5-1;return (vae.encode(v).latent_dist.mode()-mu)/sd
for j in J: j['c']=enc(j['img'],j['w'],j['h']);j['l']=enc(j['last'],j['w'],j['h']) if 'last' in j else None
del vae;L('vae enc',round(time.time()-t));t=time.time()
tr=WanTransformer3DModel.from_pretrained('wan/transformer',torch_dtype=bf,low_cpu_mem_usage=True).eval();L('load',round(time.time()-t))
S=[5*s/(1+4*s) for s in(1,.75,.5,.25)]+[0]
for j in J:
    t=time.time();g=torch.Generator().manual_seed(j.get('seed',1));F=(j['f']-1)//4+1;h,w=j['h']//16,j['w']//16;x=torch.randn(1,48,F,h,w,generator=g);e=torch.load(f"emb/{j['n'] if 'emb' not in j else j['emb']}.pt")['e'];m=torch.ones(1,1,F,h,w);m[:,:,0]=0;c=torch.zeros_like(x);c[:,:,:1]=j['c']
    if j['l'] is not None: m[:,:,-1]=0;c[:,:,-1:]=j['l']
    for a,b in zip(S[:-1],S[1:]):
        xi=x*m+c*(1-m);ts=(m[0,0,:,::2,::2]*a*1000).flatten()[None];v=tr(hidden_states=xi.to(bf),timestep=ts,encoder_hidden_states=e,return_dict=False)[0].float();x0=xi-a*v;x0=x0*m+c*(1-m);x=(1-b)*x0+b*(torch.randn(x.shape,generator=g) if j.get('sde',1) else xi+(1-a)*v);L(j['n'],round(a,3),round(time.time()-t))
    torch.save((x0*sd+mu).half(),f"lat/{j['n']}.pt");L(j['n'],'done',round(time.time()-t))
