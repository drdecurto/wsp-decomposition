```python
# Hypothesis: completion boundaries can be reconstructed exactly with the tokenizer/chat template; token-level NLL differences on gold versus generated responses will give paired dense metrics for later edits.
import os,json,numpy as np,collections,pandas as pd
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work';f=work+'/fwd_4'
for fn in sorted(os.listdir(f)):
 try:a=np.load(f+'/'+fn,mmap_mode='r',allow_pickle=True);print(fn,a.shape,a.dtype)
 except Exception as e:print(fn,e)
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'))
lp=np.load(f+'/token_logprobs.npy');print('lp',lp.shape,'finite',np.quantile(np.isfinite(lp).sum(1),[0,.25,.5,.75,1]))
# test tokenizer API and chat template tokens
r=rowmap[items[0]['id']]
print('tok methods',[x for x in ['encode','apply_chat_template'] if hasattr(tok,x)])
print('messages',r['prompt'])
try:
 s=tok.apply_chat_template(r['prompt'],tokenize=False,add_generation_prompt=True,enable_thinking=False)
 print('template str end',repr(s[-200:]))
except Exception as e:print('template err',e);s=''
enc=tok.encode(s) if s else None
print('prompt tokens',len(enc.ids) if enc else None,'ntokens meta',json.load(open(f+'/meta.json'))['n_tokens'][0])
gold=json.dumps(json.loads(r['gold_response']),ensure_ascii=False)
print('gold repr',repr(gold[:100]),'stored',repr(r['gold_response'][:100]))
# Inspect first sequence token ids via topk impossible; derive exact completion token length by trying offsets where target logprob aligns with gold tokens
# total meta n - prompt token count gives completion token count
print('completion len estimate',json.load(open(f+'/meta.json'))['n_tokens'][0]-len(enc.ids))
```