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
# reconstruct completion token ids by decoding? We need prompt length in tokens.
# Encode prompt under chat template? We don't have template here directly, but tokenizer.json may include it? Check CONFIG / files.
import os
print(os.listdir('$WSP_ROOT/models/Qwen3-8B'))
```