```python
# Hypothesis: rebuild generation ids from previous gen_1 and write to file for both comparison.
import json
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
ids=[]
with open(f'{work}/gen_1.jsonl') as f:
    for line in f:
        rec=json.loads(line)
        ids.append(rec['id'])
print(len(ids), ids[:3])
json.dump(ids, open(f'{work}/gen1_ids.json','w'))
```