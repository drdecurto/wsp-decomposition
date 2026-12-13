```python
# Precisely diff facts (model vs gold) on wrong_facts rows; and get lp margins at fwd_6 facts-value positions
import json, os, re, collections, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
def norm(v):
    if v is None: return None
    s=str(v).strip()
    try: return ('num', Fraction(s))
    except Exception: return ('str', s)
diff=collections.Counter(); exs=collections.defaultdict(list)
for r in g1:
    gold=json.loads(prac[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: continue
    mf=m.get('facts'); gf=gold['facts']
    if not isinstance(mf,dict): diff['facts_not_dict']+=1; continue
    if set(mf)!=set(gf):
        diff['keys' if set(mf)>set(gf) else 'missing_keys']+=1
        exs['keys'].append((r['id'],sorted(gf),sorted(mf))); continue
    bad=[]
    for k,v in gf.items():
        if norm(v)!=norm(mf[k]): bad.append((k,v,mf[k]))
    if bad:
        key=tuple(('null_vs' if v is None else 'val', str(b[2])[:10]) for b in bad)
        diff[(r['view'],str(bad[0][1])[:8],str(bad[0][2])[:12])]+=1
        if len(exs['factbad'])<8: exs['factbad'].append((r['id'],r['view'],bad))
print('non-correct rows facts diffs (view, goldval, modelval) top:')
for k,v in diff.most_common(18): print('  ',v,k)
print()
for i,v,b in exs['factbad']: print(' ',i,v,'| goldvsmodel:',b)
```