```python
# How often do edited facts contain units (letters in fact values)? practice (gen_7) vs transfer (gen_8); gold format
import re
def unit_rate(rows):
    k=0;t=0
    for r in rows:
        m=re.search(r'"facts"\s*:\s*\{([^}]*)\}',r['response'] or '')
        if m: t+=1; k+=bool(re.search(r'"\s*-?[\d./]+\s+[^\d\s",]+',m.group(1)))
    return k,t
for f in ['gen_7_original','gen_7_edited','gen_8_original','gen_8_edited']:
    print(f,unit_rate([json.loads(l) for l in open(f+'.jsonl')]))
P={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); P[r['id']]=r
tr=[r for r in P.values() if r['family']=='rectangle'][:1]
print(tr[0]['gold_response'][:300]); print(tr[0]['prompt'][-1]['content'][-400:])
```