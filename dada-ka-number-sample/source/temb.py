# temb.py prompts.json : encode prompts once, save emb/<name>.pt
import sys,json,torch,os,time
from transformers import AutoTokenizer,UMT5EncoderModel
P={k:v for k,v in json.load(open(sys.argv[1])).items() if not (os.path.exists(f'emb/{k}.pt') and torch.load(f'emb/{k}.pt')['p']==v)}
if P:
    t=time.time();tk=AutoTokenizer.from_pretrained('wan/tokenizer');te=UMT5EncoderModel.from_pretrained('wan/text_encoder',dtype=torch.bfloat16,low_cpu_mem_usage=True).eval();print('te',round(time.time()-t),flush=True)
    with torch.inference_mode():
        for k,v in P.items():
            i=tk([v],padding='max_length',max_length=512,truncation=True,return_tensors='pt');n=int(i.attention_mask.sum());h=te(i.input_ids[:,:n],i.attention_mask[:,:n]).last_hidden_state.float();o=torch.zeros(1,512,h.shape[-1]);o[:,:n]=h;torch.save(dict(p=v,e=o.to(torch.bfloat16)),f'emb/{k}.pt')
    print('enc',len(P),round(time.time()-t),flush=True)
