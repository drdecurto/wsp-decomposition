```python
# Summarize sweep pass 6: accuracy, status-first vs explanation-first rate, length, failures per strength
import json, collections
def rd(p): return [json.loads(l) for l in open(p)]
for f in ['gen_6_original','gen_6_s0.5','gen_6_s1','gen_6_s1.5','gen_6_s2.5']:
    R=rd(f+'.jsonl'); r0=R[0]
    keys=[k for k in r0 if k not in ('text','response','completion')]
    txt=lambda r: r.get('text') or r.get('response') or r.get('completion') or ''
    first=collections.Counter(txt(r).lstrip()[:20].split('"')[1] if '"' in txt(r)[:20] else txt(r)[:10] for r in R)
    corr=[r.get('correct') for r in R]
    print(f,len(R),sum(bool(c) for c in corr)/len(R),first.most_common(4))
print(keys)
```