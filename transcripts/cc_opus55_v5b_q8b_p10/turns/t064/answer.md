```python
# Pass 7 (sweep) results not in notes: summarize accuracy & failures per strength
import collections
def summ(f):
    R=[json.loads(l) for l in open(f)]
    k=list(R[0].keys())
    return R,k
for s in ['original','s0.5','s1','s2']:
    R,k=summ(f'gen_7_{s}.jsonl')
    g=[r.get('grade',r) for r in R]
    print(s,len(R),k[:12])
    break
```