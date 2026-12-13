```python
# Hypothesis: Qwen's fixed chat wrapper can be reconstructed directly; matching total token counts will locate the exact completion interval and reveal whether top-k data contains answer-token decisions.
import json,os,numpy as np,collections
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'))
r=rowmap[items[0]['id']]
prompt=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n'
completion=r['gold_response']
for c in [completion,completion+'<|im_end|>',completion+'<|im_end|>\n']:
 pe=tok.encode(prompt,add_special_tokens=False);ce=tok.encode(c,add_special_tokens=False);full=tok.encode(prompt+c,add_special_tokens=False)
 print('lens',len(pe.ids),len(ce.ids),len(full.ids),'meta',json.load(open(work+'/fwd_4/meta.json'))['n_tokens'][0], 'prefix',pe.ids[-5:],ce.ids[:5])
# all gold match with one template variant?
meta=json.load(open(work+'/fwd_4/meta.json'));matched=collections.Counter();offsets=[]
for i,it in enumerate(items):
 r=rowmap[it['id']];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n'
 c=r['gold_response'] if it['completion']=='gold' else it['completion']
 # generation items likely response raw + im_end
 lp=len(tok.encode(p,add_special_tokens=False).ids)
 for suffix in ['', '<|im_end|>', '<|im_end|>\n']:
  lc=len(tok.encode(c+suffix,add_special_tokens=False).ids)
  if lp+lc==meta['n_tokens'][i]:matched[suffix]+=1;offsets.append((i,lp,lc,suffix));break
 else:offsets.append((i,lp,meta['n_tokens'][i]-lp,'MISMATCH'))
print('matched',matched,'mismatches',[(i,lp,lc) for i,lp,lc,s in offsets if s=='MISMATCH'][:10])
print('offset examples',offsets[:5])
# Save completion-only mean/sum logprob: prediction for first completion token is at index promptlen-1
lparr=np.load(work+'/fwd_4/token_logprobs.npy')
metrics=[]
for i,promptlen,complen,suffix in offsets:
 # full n = promptlen+complen, completion target positions promptlen .. n-1, prediction index target-1
 vals=lparr[i,promptlen-1:promptlen+complen-1]
 r=rowmap[items[i]['id']]
 metrics.append({'i':i,'id':r['id'],'kind':'gold' if items[i]['completion']=='gold' else 'base','family':r['family'],'view':r['view'],'language':r['language'],'n':complen,'sum':np.nansum(vals),'mean':np.nanmean(vals),'min':np.nanmin(vals)})
mdf=pd.DataFrame(metrics);mdf.to_csv(work+'/tf4_metrics.csv',index=False)
print(mdf.groupby(['kind','family'])['mean'].agg(['mean','median','count']).round(3).to_string())
print('gold overall',mdf[mdf.kind=='gold']['mean'].describe().round(3).to_dict())
# Paired NLL per token with length-normalized means (base responses varying length)
g=mdf[mdf.kind=='gold'].set_index('id');b=mdf[mdf.kind=='base'].set_index('id');common=g.index.intersection(b.index)
print('paired mean NLL gold/base',g.loc[common,'mean'].mean(),b.loc[common,'mean'].mean(),'gold better fraction',(g.loc[common,'mean'].values>b.loc[common,'mean'].values).mean())
print('gold nll by view',g.groupby('view')['mean'].mean().round(3).to_dict())
```