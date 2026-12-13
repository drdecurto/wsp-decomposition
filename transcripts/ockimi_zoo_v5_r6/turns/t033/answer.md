```python
# Summarize the candidate-2 dose response and diagnose exact gold-vs-output mismatches by family/view.
from fractions import Fraction

def loadgen(p): return {r['id']:r for r in map(json.loads,open(p))}
def summ(p):
    rr=list(loadgen(p).values()); n=len(rr)
    return {'n':n,'acc':round(sum(r['correct'] for r in rr)/n,4),'fail':dict(collections.Counter(r['failure'] for r in rr if not r['correct'])),'cut':sum(r['finish_reason']!='stop' for r in rr),'tok':round(np.mean([r['completion_tokens'] for r in rr]),1)}
for p in sorted(glob.glob(WORK+'/gen_[256]*.jsonl')):
    print(os.path.basename(p),summ(p))
print('\nMETA candidate2',open(WORK+'/candidate_mlp_circuits_meta.json').read())
print('\nlogitlens',open(WORK+'/logitlens.json').read()[:5000])
print('\nSVD',open(WORK+'/svdinfo.json').read()[:2000])
# gold lookup and mismatch categories on baseline dev
rr=list(loadgen(WORK+'/gen_1.jsonl').values()); byid={r['id']:r for r in rows}
for fam in sorted(set(r['family'] for r in rr)):
    ss=[r for r in rr if r['family']==fam]
    print(fam,len(ss),sum(r['correct'] for r in ss),collections.Counter(r['failure'] for r in ss if not r['correct']))
print('\nEXAMPLES')
for r in [x for x in rr if not x['correct']][:8]:
    pr=byid[r['id']]
    print('\n',r['family'],r['language'],r['view'],r['failure'])
    print('gold',pr['gold_response'][:450])
    print('pred',r['response'][:450])
```