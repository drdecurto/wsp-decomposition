```python
import json
from collections import Counter
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r

def factdiff(mf, gf):
    diffs=[]
    for k in set(mf)|set(gf):
        if k not in mf: diffs.append(f'missing:{k}')
        elif k not in gf: diffs.append(f'extra:{k}')
        elif str(mf[k])!=str(gf[k]): diffs.append(f'{k}:{mf[k]!r}!={gf[k]!r}')
    return diffs

cnt=Counter()
examples=defaultdict= {}
for r in rows:
    if r['failure']!='wrong_facts': continue
    g=gold[r['id']]; gr=json.loads(g['gold_response'])
    try: resp=json.loads(r['response'])
    except: continue
    for d in factdiff(resp.get('facts',{}), gr.get('facts',{})):
        key=d.split(':')[0].split('=')[0]+':'+ (d.split(':')[1].split('=')[0] if ':' in d else '')
        cnt[d.split(':')[0]+':'+d.split(':')[1].split('=')[0] if ':' in d else d]+=1
for k,v in cnt.most_common(30): print(v,k)
```