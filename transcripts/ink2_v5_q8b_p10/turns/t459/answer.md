```python
import numpy as np, json
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lp=np.load(p+'fwd_2/token_logprobs.npy')
items=json.load(open(p+'tf_items.json'))
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['id'] in set(it['id'] for it in items):
            rows[r['id']]=r
# check gold response token counts by encoding gold text
for i in range(3):
    it=items[i]; gold=rows[it['id']]['gold_response']
    ids=tok.encode(gold).ids
    print(i, it['id'], 'gold tokens', len(ids), 'lp len', lp.shape[1])
```