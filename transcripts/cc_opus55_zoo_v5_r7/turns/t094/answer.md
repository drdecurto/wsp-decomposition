```python
# Paired analysis of pass8 (transfer) + check fwd_9 meta + whether edited == E3_saved
from collections import Counter
o=[json.loads(l) for l in open('gen_8_original.jsonl')]; e=[json.loads(l) for l in open('gen_8_edited.jsonl')]
import math
d=[int(b['correct'])-int(a['correct']) for a,b in zip(o,e)]
n=len(d); m=sum(d)/n; sd=(sum((x-m)**2 for x in d)/(n-1))**.5
print('transfer paired', m*100, sd/n**.5*100, Counter(d))
print(list(e[0].keys()))
fk=[k for k in e[0] if k in('failure','fail','category','reason')]
for nm,rows in (('o',o),('e',e)): print(nm,Counter(r.get(fk[0]) for r in rows) if fk else None)
print(sorted(os.listdir('fwd_9')), open('fwd_9/meta.json').read()[:400])
print(sorted(os.listdir('edited')), sorted(os.listdir('E3_saved')))
```