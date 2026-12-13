```python
# Did the edit move the first key to 'explanation' (mechanism check), and where do new schema/json failures come from?
import re
def load_g(f): return [json.loads(l) for l in open(f)]
for tag in ['original','s0.5','s1','s2']:
    g=load_g(f'gen_10_{tag}.jsonl')
    txtk=[k for k in g[0] if 'text' in k or 'response' in k or 'completion' in k]
    fk=[]
    for r in g:
        t=r[txtk[0]]; m=re.search(r'"(\w+)"',t); fk.append(m.group(1) if m else None)
    from collections import Counter
    print(tag, txtk[0], Counter(fk).most_common(4))
open('notes.md','a').write("\n- pass10 sweep cand_steer2 (L24 down_proj rank-1, rel 17.9%) on 128 hold: orig 10.9%; a=.25 +0.8, a=.5 +3.9(se3.0), a=1 +3.9(se2.3, 7 w->r, 2 r->w), a=2 +2.3. Keep a=1.\n")
```