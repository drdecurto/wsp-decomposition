```python
import os, json
from collections import Counter
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
cnt = Counter()
ex = []
for line in open(prac):
    r = json.loads(line)
    if r['family']!='mean': continue
    gold = json.loads(r['gold_response'])
    f = gold['facts']
    # try ints
    try:
        wa=int(f.get('weight_a')); wb=int(f.get('weight_b'))
    except:
        cnt['nonint']+=1
        continue
    cnt[(wa==0, wb==0, gold['status'])]+=1
    if wa==0 and len(ex)<5:
        ex.append((r['id'], r['view'], r['language'], gold['status'], gold['answer'], gold['facts']))
for k,v in sorted(cnt.items(), key=lambda x:str(x[0])):
    print(k,v)
for e in ex: print(e)
```