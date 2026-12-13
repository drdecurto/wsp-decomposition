```python
# Hypothesis: the promising strength-4 common edit works by changing response-order/derivation behavior; verify candidate4 provenance and identify a recipe whose sparse edit preserves exact rational answers.
import json, numpy as np, torch, collections, os
from safetensors import safe_open
with safe_open(work+'/candidate4/model.layers.35.mlp.down_proj.weight.safetensors',framework='pt') as f:w4=f.get_tensor('t')
d4=w4-load_original('model.layers.35.mlp.down_proj.weight')
print('cand4 down35 source cosines')
for a in ADAPTERS:
 d=adapter_delta(a,'model.layers.35.mlp.down_proj.weight')
 print(a,round(float((d4*d).sum()/(d4.norm()*d.norm())),4))
# adapter cross-seed and recipe agreement by layer/proj, plus logit-lens contract scores per rank-1 B direction (unembedding projection only; no network simulation)
# Load unembedding rows for contract tokens solely for weight analysis
W=load_original('lm_head.weight')
contracts=['/','.', 'null','?','"','solved','needs_clarification']
for s in contracts:
 ids=tok.encode(s,add_special_tokens=False).ids
 print('token',repr(s),ids,[repr(tok.decode([i])) for i in ids])
# Common vs v4 source compare candidate4 full tensor
for name in meta4:
 fn=work+'/candidate4/'+name+'.safetensors'
 with safe_open(fn,framework='pt') as f:ww=f.get_tensor('t')
 dd=ww-load_original(name)
 scores=[]
 for a in ADAPTERS:
  d=adapter_delta(a,name);scores.append((float((dd*d).sum()/(dd.norm()*d.norm())),a))
 print(name,sorted(scores,reverse=True)[:3])
# summarize positive pass2 subtype effects without long text
for s in ['2','4']:
 gs=p2[s]; c=collections.Counter()
 for a,b in zip(p2o,gs):
  r=rows[a['id']];go=json.loads(r['gold_response'])
  if not a['correct'] and b['correct']:
   try:oo=json.loads(a['response']);ob=json.loads(b['response'])
   except:c['other_w2r'];continue
   if go['status']=='needs_clarification' and oo.get('facts')!=go['facts'] and ob.get('facts')==go['facts']:c['null_repair']
   elif a['failure']=='cut_at_max_tokens':c['cut_repair']
   elif go['status']=='solved' and oo.get('answer')!=go['answer'] and ob.get('answer')==go['answer']:c['answer_repair']
   else:c['other_w2r']
  if a['correct'] and not b['correct']:c['r2w_'+str(b['failure'])]
 print('pass2',s,c)
```