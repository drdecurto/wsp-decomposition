```python
import json, collections, math
p='$WSP_ROOT/wsp/practice_v2/'
view_count=collections.Counter(); fam_count=collections.Counter()
rows=[]
with open(p+'practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        view_count[r['view']]+=1; fam_count[r['family']]+=1
        if r['split']=='practice': rows.append(r)
print('views:', view_count)
print('families:', fam_count)
print(len(rows))
null_gold=collections.Counter(); total_gold=collections.Counter()
for r in rows:
    gold=json.loads(r['gold_response'])
    for k,v in gold['facts'].items():
        total_gold[r['view']]+=1
        if v is None: null_gold[r['view']]+=1
print('null gold facts by view:', null_gold)
print('total gold facts by view:', total_gold)
```