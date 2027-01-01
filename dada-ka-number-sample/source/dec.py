# dec.py names... : decode latents to frames (fast tiny decoder; FULL=1 uses the big one)
import sys,os,time,torch,numpy as np,cv2
torch.set_grad_enabled(False);full=os.environ.get('FULL')=='1';t=time.time()
if full:
    from diffusers import AutoencoderKLWan
    vae=AutoencoderKLWan.from_pretrained('wan/vae',torch_dtype=torch.bfloat16).eval()
else:
    sys.path.insert(0,'ref');from taehv import TAEHV
    import json;c=json.load(open('wan/vae/config.json'));mu=torch.tensor(c['latents_mean']).view(1,-1,1,1,1);sd=torch.tensor(c['latents_std']).view(1,-1,1,1,1);T=TAEHV('ref/taew2_2.pth').eval()
for n in sys.argv[1:]:
    z=torch.load(f'lat/{n}.pt').float()
    if full: v=vae.decode(z.bfloat16(),return_dict=False)[0][0].float().permute(1,2,3,0)/2+.5
    else: v=T.decode_video(((z-mu)/sd).permute(0,2,1,3,4),parallel=False,show_progress_bar=False)[0].permute(0,2,3,1)
    v=(v.clamp(0,1)*255).round().byte().numpy();os.makedirs(f'clip/{n}',exist_ok=True)
    for i,f in enumerate(v): cv2.imwrite(f'clip/{n}/{i:03d}.png',f[:,:,::-1])
    print(n,v.shape,round(time.time()-t),flush=True)
