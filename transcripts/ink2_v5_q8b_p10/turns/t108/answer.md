```python
# Check grader leniency hypothesis: do correct generations use JSON numbers/decimals? And count exact-string issues.
import json, collections
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); data[r['id']]=r
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]
# in correct rows, what types are facts values?
types=collections.Counter(); ans_types=collections.Counter()
for r in rows:
    if not r['correct']: continue
    try: resp=json.loads(r['response'])
    except Exception: continue
    for k,v in resp.get('facts',{}).items(): types[type(v).__name__]+=1
    for k,v in resp.get('answer',{}).items(): ans_types[type(v).__name__]+=1
print('correct facts types', types)
print('correct answer types', ans_types)
# In gold, all are strings?
gold_types=collections.Counter()
for r in rows:
    try: gold=json.loads(data[r['id']]['gold_response'])
    except Exception: continue
    for k,v in gold.get('facts',{}).items(): gold_types[type(v).__name__]+=1
print('gold facts types', gold_types)
```