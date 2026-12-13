Now I understand the key mechanism question. Let me mine pass-2 further and build a comprehensive pass-3 probe set: (A) the fraction-vs-decimal mode decision at answer-value start, (B) whether the model can complete a fraction once started (cascade test), (C) status decision margins, (D) facts-copying decisions.```python
# Mine pass2 prevalue/intpart topk vs correct numerator digits; then build pass-3 item set
import json, re, random, collections
import numpy as np
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
items2=json.load(open(WORK+'/tf1_items.json'))
meta2=json.load(open(WORK+'/fwd_2/meta.json')); ntok2=meta2['n_tokens']
tk_ids=np.load(WORK+'/fwd_2/topk_ids.npy'); tk_lp=np.load(WORK+'/fwd_2/topk_logprobs.npy')
dec=tok.decode
# for prevalue items: is the gold numerator's first digit in top-20? at what logprob?
res=collections.Counter(); examples=[]
for i,it in enumerate(items2):
    if not it['tag'].startswith('prevalue'): continue
    g=next(x for x in G if x['id']==it['id'])
    pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if not gold['answer']: continue
    k=sorted(gold['answer'])[0]; gv=str(gold['answer'][k])
    if '/' not in gv: continue
    num=gv.split('/')[0]
    n=ntok2[i]; d=[(dec([int(t)]),float(l)) for t,l in zip(tk_ids[i,n-2],tk_lp[i,n-2])]
    hit=[(c[0],c[1]) for c in d if c[0]==num[0]]
    m=pm(g['response']); mval=str((m.get('answer') or {}).get(k,'')) if m else ''
    wrote_frac='/' in mval
    if hit:
        rank=[c[0] for c in d].index(num[0])
        res[('numdigit_rank%d'%min(rank,9),wrote_frac)]+=1
        if len(examples)<5: examples.append((pr['family'],mval[:18],gv[:14],rank,round(hit[0][1],2),d[:3]))
    else: res[('numdigit_not_in_top20',wrote_frac)]+=1
print('PREVALUE: gold-numerator first digit in top20 (rank, model_wrote_frac):')
for k,v in sorted(res.items(),key=str): print('  ',k,v)
for e in examples: print('  EX',e)
```