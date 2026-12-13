```python
# Analyze gen_3 by prompt variant (A/B/C/D): accuracy, format mode (frac/dec), status accuracy,
# and whether the right value appears anywhere. This tells us if the failures are prompt-addressable
# (=> a weight edit must implement the same mechanism) or not.
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
meta={ (m['id'],m['v']):m for m in json.loads(open(W+'/pv_meta.json').read()) }
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
# variant assignment: rows are in problems order; G rows align with pv_problems order
pv=json.loads(open(W+'/pv_problems.json').read())
assert len(G)==len(pv), (len(G), len(pv))
res=collections.defaultdict(lambda: collections.Counter())
pairs=collections.defaultdict(list)
for r,pid in zip(G,pv):
    m=meta[(pid, None)] if False else None
for r,pid in zip(G,pv):
    # find variant by matching prompt? meta list is aligned to problems order too
    pass
meta_list=json.loads(open(W+'/pv_meta.json').read())
assert len(meta_list)==len(G)
for r,m in zip(G,meta_list):
    v=m['v']; st=m['status']
    res[(v,st)]['n']+=1; res[(v,st)]['ok']+=int(bool(r['correct']))
    res[('ALL',st)]['n']+=1; res[('ALL',st)]['ok']+=int(bool(r['correct']))
    pairs[m['id']].append((v, bool(r['correct']), r['response']))
for v in ['A','B','C','D','ALL']:
    line='%-4s ' % v
    for st in ['solved','needs_clarification','infeasible','unbounded']:
        c=res[(v,st)]; n=c['n']; k=c['ok']
        line+=' %-17s %2d/%2d (%.2f)' % (st[:8], k, n, k/n if n else 0)
    tot=res[(v,'ALL')]; 
    print(line)
# McNemar-style paired counts A vs D on solved
b=collections.Counter()
for pid,rows in pairs.items():
    d=dict((v,ok) for v,ok,_ in rows)
    if 'solved'==json.loads(P[pid]['gold_response'])['status']:
        b[('A',d['A']),('D',d['D'])]+=1
print('paired A->D on solved rows:', dict(b))
# representation mode per variant on solved-expected rows
mode=collections.defaultdict(collections.Counter)
for r,m in zip(G,meta_list):
    if m['status']!='solved': continue
    try: ma=json.loads(r['response'], parse_float=str).get('answer') or {}
    except Exception: continue
    s=' '.join(str(v) for v in ma.values())
    md='frac' if '/' in s else ('dec' if '.' in s else ('int' if s else 'empty'))
    mode[m['v']][md]+=1
print('representation mode by variant:', {v:dict(c) for v,c in mode.items()})
```