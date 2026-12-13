```python
# Inspect tokenization and existing forward metadata to design compact decision-point probes for numeric types and separators.
import json, numpy as np, os, collections
for s in ['1','12','123','1234','12.34','123.4','1234.5','42197','1562','17592','764','34742','1654','34742/21','"34742','"42197']:
    ids=tok.encode(s,add_special_tokens=False).ids
    print(repr(s),ids,[tok.decode([i]) for i in ids])
print('meta2',json.load(open('fwd_2/meta.json')).keys(),str(json.load(open('fwd_2/meta.json')))[:1200])
print('meta5',json.load(open('fwd_5/meta.json')))
print('meta6',json.load(open('fwd_6/meta.json')))
print('TF arrays',np.load('fwd_2/token_logprobs.npy',mmap_mode='r').shape,np.load('fwd_2/mlp_act_L35.npy',mmap_mode='r').shape)
# original output lengths and categories by answer gold integer/fraction
for typ in ['integer','fraction']:
    rr=[]
    for r in G:
        gg=json.loads(R[r['id']]['gold_response']); aa=gg.get('answer',{})
        if len(aa)==1 and (('/' not in next(iter(aa.values())))==(typ=='integer')):rr.append(r)
    print(typ,len(rr),sum(x['correct'] for x in rr),collections.Counter(x['failure'] for x in rr))
```