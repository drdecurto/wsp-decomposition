```python
# QUANTIFY TARGET 1: null vs "?" on needs-expected rows; inspect fwd_5 fact_missing decision point
import json, collections, re, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
def classify(r):
    gold=json.loads(byid[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: return 'unparseable'
    if m.get('status')!=gold['status']: return 'status'
    if m.get('answer')!={}: return 'answer_nonempty'
    gf,mf=gold['facts'],m.get('facts')
    if not isinstance(mf,dict) or set(gf)!=set(mf): return 'facts_keys'
    nulldiff=[]; otherdiff=[]
    for k in gf:
        g,mm=gf[k],mf[k]
        if g is None:
            if mm is None: continue
            nulldiff.append((k,mm))
        else:
            if mm is None: otherdiff.append((k,'null-vs-val'))
            else:
                try: same=Fraction(str(g))==Fraction(str(mm)) and str(g)==str(mm)
                except Exception: same=False
                if not same: otherdiff.append((k,g,mm))
    if nulldiff and not otherdiff: return 'null_only'
    if nulldiff and otherdiff: return 'null_and_other'
    if otherdiff: return 'other_facts'
    return 'correct'
for g in ['gen_1','gen_3','gen_4']:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    ne=[r for r in rs if r['expected_status']=='needs_clarification']
    c=collections.Counter(classify(r) for r in ne)
    print(g,'needs-expected',len(ne),dict(c))
# fwd_5: fact_missing items - text tails and topk at last position
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
m5=json.load(open(W+'/fwd_5/meta.json')); s=m5['n_tokens']
nl5=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
ti=np.load(W+'/fwd_5/topk_ids.npy',mmap_mode='r'); tl=np.load(W+'/fwd_5/topk_logprobs.npy',mmap_mode='r')
def dec(x): return tok.decode([int(x)])
fm=[i for i,x in enumerate(tf5m) if x['tag']=='fact_missing']
print('\nfact_missing n=',len(fm))
print('tail:',repr(tf5t[fm[0]][-60:]))
for i in fm[:8]:
    p=nl5[i]-1
    ids=ti[i,p,:]; lg=tl[i,p,:]
    print(' top8:',[(dec(ids[j]),round(float(lg[j]),2)) for j in range(8)])
# where does 'null' rank per item (search topk for token containing 'null')
nid=[t for t in range(151936) if 'null' in tok.decode([t])][:20]
print('null-ish token ids:',[(t,repr(tok.decode([t]))) for t in nid])
fp=[i for i,x in enumerate(tf5m) if x['tag']=='fact_present']
print('\nfact_present tail:',repr(tf5t[fp[0]][-60:]))
for i in fp[:3]:
    p=nl5[i]-1
    ids=ti[i,p,:]; lg=tl[i,p,:]
    print(' top6:',[(dec(ids[j]),round(float(lg[j]),2)) for j in range(6)])
```