# flux.py jobs.json : FLUX.2 klein 4B (int8 OpenVINO). refs = pictures whose character/scene must be kept. jobs: n,p,w,h,refs[],seed
import sys,json,os,time,gc,numpy as np,cv2,openvino as ov,openvino_tokenizers
OUT='art';os.makedirs(OUT,exist_ok=True);J=[j for j in json.load(open(sys.argv[1])) if not os.path.exists(f"{OUT}/{j['n']}.png")]
if not J: sys.exit()
c=ov.Core();cfg={'PERFORMANCE_HINT':'LATENCY','INFERENCE_PRECISION_HINT':'bf16'};L=lambda *a:print(*a,flush=True);t=time.time()
V=json.load(open('flux/vae_decoder/config.json'));mu_=np.array(V['bn_running_mean_data'],np.float32)[None,:,None,None];sd_=np.sqrt(np.array(V['bn_running_var_data'],np.float32)+V['batch_norm_eps'])[None,:,None,None]
tk=c.compile_model('flux/tokenizer/openvino_tokenizer.xml','CPU');m=c.read_model('flux/text_encoder/openvino_model.xml')
keep=[[o for o in m.outputs if f'hidden_states.{k}' in o.get_names()][0].get_node().input_value(0) for k in(9,18,27)];m=ov.Model(keep,m.get_parameters());te=c.compile_model(m,'CPU',cfg);E={}
for j in J:
    i=tk([f"<|im_start|>user\n{j['p']}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"])['input_ids'];i=i[i!=151643][None];n=i.shape[1];ids=np.full((1,512),151643,np.int64);ids[:,:n]=i;a=np.zeros((1,512),np.int64);a[:,:n]=1;r=te([ids,a]);E[j['n']]=np.stack([r[k] for k in range(3)],2).reshape(1,512,-1).copy()
del te,m;gc.collect();L('text',round(time.time()-t));t=time.time()
ve=c.compile_model('flux/vae_encoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'f32'});R={}
pk=lambda z:z.reshape(1,z.shape[1],-1).transpose(0,2,1)
def enc(p,mx=480*640):
    im=cv2.imread(p)[:,:,::-1];s=min(1,(mx/(im.shape[0]*im.shape[1]))**.5);w,h=[int(v*s)//16*16 for v in(im.shape[1],im.shape[0])];im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);x=(im.transpose(2,0,1)[None]/127.5-1).astype(np.float32);z=ve(x)[0][:,:32];H,W_=z.shape[2:];z=z.reshape(1,32,H//2,2,W_//2,2).transpose(0,1,3,5,2,4).reshape(1,128,H//2,W_//2);return (z-mu_)/sd_
for j in J:
    for p in j.get('refs',[]): R[p]=R.get(p) if p in R else enc(p,j.get('mx',480*640))
del ve;gc.collect();tr=c.compile_model('flux/transformer/openvino_model.xml','CPU',cfg);vd=c.compile_model('flux/vae_decoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'f32'});L('load',round(time.time()-t))
grid=lambda T,h,w:np.stack([g.ravel() for g in np.meshgrid([T],np.arange(h),np.arange(w),[0],indexing='ij')],1).astype(np.float32)
tid=np.zeros((1,512,4),np.float32);tid[0,:,3]=np.arange(512)
def emu(n,s=4):
    a1,b1=8.73809524e-05,1.89833333;a2,b2=0.00016927,0.45666666
    if n>4300: return a2*n+b2
    m2=a2*n+b2;m1=a1*n+b1;a=(m2-m1)/190;return a*s+m2-200*a
for j in J:
    t=time.time();h,w=j['h']//16,j['w']//16;S=j.get('s',4);e=np.exp(emu(h*w,S));s=np.linspace(1,1/S,S);s=np.append(e/(e+(1/s-1)),0);x=np.random.default_rng(j.get('seed',1)).standard_normal((1,h*w,128)).astype(np.float32);rf=[R[p] for p in j.get('refs',[])];I=np.concatenate([grid(0,h,w)]+[grid(10+10*k,*z.shape[2:]) for k,z in enumerate(rf)])[None]
    for a,b in zip(s[:-1],s[1:]):
        v=tr({'hidden_states':np.concatenate([x]+[pk(z) for z in rf],1).astype(np.float32),'encoder_hidden_states':E[j['n']],'timestep':np.array([a],np.float32),'img_ids':I,'txt_ids':tid})[0][:,:h*w];x=x+np.float32(b-a)*v
    z=x.transpose(0,2,1).reshape(1,128,h,w)*sd_+mu_;z=z.reshape(1,32,2,2,h,w).transpose(0,1,4,2,5,3).reshape(1,32,h*2,w*2);im=vd(z.astype(np.float32))[0][0].transpose(1,2,0);cv2.imwrite(f"{OUT}/{j['n']}.png",((im/2+.5).clip(0,1)*255).round().astype(np.uint8)[:,:,::-1]);L(j['n'],round(time.time()-t))
