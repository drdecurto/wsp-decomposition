```python
# Analyze fwd_5: exact tokenization at fact_missing decision; verify what t=n-2 predicts; get null vs ? margins
import json, collections, re, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F=W+'/fwd_5'
texts=json.load(open(W+'/tf5_texts.json')); tmeta=json.load(open(W+'/tf5_meta.json'))
m5=json.load(open(F+'/meta.json'))
s=m5['n_tokens']; nl=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
tki=np.load(F+'/topk_ids.npy',mmap_mode='r'); tkl=np.load(F+'/topk_logprobs.npy',mmap_mode='r')
def dec(x): return tok.decode([int(x)])
def enc(s): return tok.encode(s).ids
NULL=enc('null')[0]
fm=[i for i,x in enumerate(tmeta) if x['tag']=='fact_missing']
print('n fact_missing',len(fm))
for i in fm[:6]:
    t=texts[i]; n=nl[i]
    ids=enc(t)
    print('n_enc',len(ids),'nl',n)
    print('  text tail:',repr(t[-42:]))
    print('  last5 toks:',[repr(dec(ids[j])) for j in range(len(ids)-5,len(ids))])
    # distribution at position n-2 (predicts token n-1) and n-1 (predicts n, nonexistent)
    for p in [n-3,n-2,n-1]:
        top=[(dec(tki[i,p,k]),round(float(tkl[i,p,k]),2)) for k in range(6)]
        print(f'  pos {p}: pred token {p+1} = {[repr(dec(ids[p+1]))[1:-1] if p+1<len(ids) else "NA"]}; top6 {top}')
# token ids for '?' variants
for s in ['?','"?',' ?','?"','??"']:
    e=enc(s); print(repr(s), e, [repr(dec(x)) for x in e])
```