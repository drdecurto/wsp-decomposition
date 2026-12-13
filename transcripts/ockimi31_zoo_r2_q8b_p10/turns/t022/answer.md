```python
# Hypothesis: the no-thinking prefix is four tokens and the logprob arrays are shifted by one; inspect first generated-token predictions to find the exact offset before trusting any TF metric.
import json,numpy as np,os
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'))
i=0;r=rowmap[items[i]['id']];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n';c=r['gold_response']
pe=tok.encode(p,add_special_tokens=False);ce=tok.encode(c,add_special_tokens=False)
ids=np.load(work+'/fwd_4/topk_ids.npy')[i];lps=np.load(work+'/fwd_4/topk_logprobs.npy')[i]
print('promptlen',len(pe.ids),'gold first ids/tokens',list(zip(ce.ids[:12],ce.tokens[:12])))
for t in range(len(pe.ids)-2,len(pe.ids)+9):
 print('t',t,'top',[(int(x),tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids[t,:4],lps[t,:4])])
# locate positions where '{"' top1 around prompt end
print('gold tokens full',ce.tokens[:20])
print('n diff suffix candidates',tok.encode('<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n',add_special_tokens=False).ids[-12:])
```