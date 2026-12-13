```python
# Hypothesis: canonical minified gold is itself highly off-policy (base writes pretty JSON); compare under a common serialized reference and use base-response likelihood to select behaviorally relevant edits.
import json,numpy as np,pandas as pd,collections
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'));lp=np.load(work+'/fwd_4/token_logprobs.npy')
# actual assistant text starts after four-token no-thinking wrapper; prompt length from direct tokenizer, predictions start at promptlen+3 (0-index)
metrics=[]
for i,it in enumerate(items):
 r=rowmap[it['id']];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n';c=r['gold_response'] if it['completion']=='gold' else it['completion']
 plen=len(tok.encode(p,add_special_tokens=False).ids);clen=len(tok.encode(c,add_special_tokens=False).ids);start=plen+4
 # topk shows token at t222 after prompt219: wrapper len4 and '{"' at t222, so first prediction t222 not 221? t222 top is '{\n' => actual start 222 = plen+3
 start=plen+3
 vals=lp[i,start:start+clen]
 metrics.append({'i':i,'id':r['id'],'kind':'gold' if it['completion']=='gold' else 'base','family':r['family'],'view':r['view'],'language':r['language'],'n':clen,'sum':np.nansum(vals),'mean':np.nanmean(vals)})
mdf=pd.DataFrame(metrics);mdf.to_csv(work+'/tf4_metrics.csv',index=False)
print(mdf.groupby(['kind','family'])['mean'].agg(['mean','median','count']).round(3).to_string())
g=mdf[mdf.kind=='gold'].set_index('id');b=mdf[mdf.kind=='base'].set_index('id');common=g.index.intersection(b.index)
print('paired gold/base mean',g.loc[common,'mean'].mean(),b.loc[common,'mean'].mean(),'gold preferred',(g.loc[common,'mean'].values>b.loc[common,'mean'].values).mean())
# verify first 10 gold log probs at shifted positions against tokens
r=rowmap[items[0]['id']];ce=tok.encode(r['gold_response'],add_special_tokens=False);plen=len(tok.encode(''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n',add_special_tokens=False).ids)
print('first gold token/lps',list(zip(ce.tokens[:12],np.round(lp[0,plen+3:plen+15],2))))
# pooled last hidden state separates response kinds? mean distances (could be token artifacts)
for l in [0,18,30,34,35,36]:
 H=np.load(work+f'/fwd_4/hidden_L{l}.npy');print('L',l,'gold/base norm',np.linalg.norm(H[::2],axis=1).mean(),np.linalg.norm(H[1::2],axis=1).mean(),'cos paired',np.mean(np.sum(H[::2]*H[1::2],1)/(np.linalg.norm(H[::2],axis=1)*np.linalg.norm(H[1::2],axis=1))))
```