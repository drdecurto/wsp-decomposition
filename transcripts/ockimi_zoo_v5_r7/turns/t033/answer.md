```python
# Identify test-like practice families and quantify baseline failures by family/view; inspect compact paired outcomes of the two unsuccessful edits.
from collections import Counter, defaultdict
stats=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print('stats keys',stats.keys()); print(str(stats)[:3000])
base=[json.loads(x) for x in open('gen_1.jsonl')]
by=defaultdict(lambda:[0,0,Counter()])
for r in base:
    z=by[r['family']]; z[0]+=int(r['correct']); z[1]+=1; z[2][r['failure']]+=1
print('baseline by family')
for k,v in sorted(by.items()): print(k,v[0],v[1],round(v[0]/v[1],3),dict(v[2]))
for suffix in ['gen_2_s1.jsonl','gen_3_s1.5.jsonl','gen_3_s1.jsonl']:
    rr=[json.loads(x) for x in open(suffix)]; oo=[json.loads(x) for x in open(suffix.replace(suffix.split('/')[-1],'gen_2_original.jsonl' if '_2_' in suffix else 'gen_3_original.jsonl'))]
    od={r['id']:r for r in oo}; print('\n',suffix)
    for fam in sorted(set(r['family'] for r in rr)):
        z=[r for r in rr if r['family']==fam]; n=len(z); a=sum(r['correct'] for r in z); b=sum(od[r['id']]['correct'] for r in z)
        if n>=3: print(fam,n,b,'->',a)
print('all practice families', Counter(r['family'] for r in hold_rows+baseline_sel))
```