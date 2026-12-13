```python
# same check, pick the actual text field
g=load_g('gen_10_original.jsonl'); print({k:type(v).__name__ for k,v in g[0].items()})
from collections import Counter
for tag in ['original','s0.5','s1','s2']:
    g=load_g(f'gen_10_{tag}.jsonl')
    k=[k for k,v in g[0].items() if isinstance(v,str) and len(v)>50][0]
    fk=[(re.search(r'"(\w+)"',r[k]) or [None,None])[1] for r in g]
    print(tag,k,Counter(fk).most_common(4))
open('notes.md','a').write("\n- pass10 sweep cand_steer2 (L24 down_proj rank-1, rel 17.9%) on 128 hold: orig 10.9%; a=.25 +0.8, a=.5 +3.9(se3.0), a=1 +3.9(se2.3, 7 w->r, 2 r->w), a=2 +2.3. Keep a=1.\n")
```