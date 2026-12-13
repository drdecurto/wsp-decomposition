```python
# Hypothesis: the five-token constant offset is a fixed chat suffix; use total-length completion boundaries and inspect token strings/logprobs to verify before using TF as a metric.
import json,os,numpy as np,pandas as pd,collections
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'));meta=json.load(open(work+'/fwd_4/meta.json'))
i=0;r=rowmap[items[i]['id']];c=r['gold_response'];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n'
print('special ids',tok.token_to_id('<|im_end|>'),tok.token_to_id('<|endoftext|>'),tok.encode('<|im_end|>\n',add_special_tokens=False).ids)
print('completion token strings',tok.encode(c,add_special_tokens=False).tokens[:20])
# n discrepancy constant?
diffs=[]
for i,it in enumerate(items):
 r=rowmap[it['id']];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n';c=r['gold_response'] if it['completion']=='gold' else it['completion']
 lp=len(tok.encode(p,add_special_tokens=False).ids);lc=len(tok.encode(c,add_special_tokens=False).ids);diffs.append(meta['n_tokens'][i]-lp-lc)
print('n diff counts',collections.Counter(diffs))
# likely 4 suffix tokens thinking disabled + im_end/newline. inspect common Qwen3 no-think text
suffix='<|im_end|>\n'
print('suffix tokens',tok.encode(suffix,add_special_tokens=False).ids,tok.encode(suffix,add_special_tokens=False).tokens)
# Use actual completion start = promptlen+4 (empty think block tokens) and total end; calculate completion NLL excluding control suffix (last2)
lparr=np.load(work+'/fwd_4/token_logprobs.npy');metrics=[]
for i,it in enumerate(items):
 r=rowmap[it['id']];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n';c=r['gold_response'] if it['completion']=='gold' else it['completion']
 plen=len(tok.encode(p,add_special_tokens=False).ids);clen=len(tok.encode(c,add_special_tokens=False).ids);start=plen+4
 vals=lparr[i,start-1:start+clen-1]
 metrics.append({'i':i,'id':r['id'],'kind':'gold' if it['completion']=='gold' else 'base','family':r['family'],'view':r['view'],'language':r['language'],'n':clen,'sum':np.nansum(vals),'mean':np.nanmean(vals)})
mdf=pd.DataFrame(metrics);mdf.to_csv(work+'/tf4_metrics.csv',index=False)
print(mdf.groupby(['kind','family'])['mean'].agg(['mean','median','count']).round(3).to_string())
g=mdf[mdf.kind=='gold'].set_index('id');b=mdf[mdf.kind=='base'].set_index('id');common=g.index.intersection(b.index)
print('paired gold/base mean',g.loc[common,'mean'].mean(),b.loc[common,'mean'].mean(),'gold preferred',(g.loc[common,'mean'].values>b.loc[common,'mean'].values).mean())
# print first 15 predicted logprobs and gold tokens alignment to ensure high probs where plausible
print('first gold token/lp',list(zip(tok.encode(c,add_special_tokens=False).tokens[:10],np.round(vals[:10],2))) if False else list(zip(tok.encode(r['gold_response'],add_special_tokens=False).tokens[:12],np.round(metrics[0]['mean'],2))))
print('gold mean quantiles',g['mean'].quantile([0,.25,.5,.75,1]).to_dict())
```