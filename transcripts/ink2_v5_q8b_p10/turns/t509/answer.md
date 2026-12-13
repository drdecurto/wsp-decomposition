```python
# Compute rank of gold token in top-k at each position, and mean gold logprob
import numpy as np, json, os, collections
from tokenizers import Tokenizer
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
tkz = Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
items = json.load(open('tf_items.json'))
# We need the token ids of gold completions. tf used chats= prompt + gold completion.
# token_logprobs[i,t] = log p(token t+1). Need full token sequence; not stored. But we can reconstruct prompt ids from practice data locally? tokenizers is allowed.
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    byid = {}
    for line in f:
        r = json.loads(line)
        if r['id'] in {it['id'] for it in items}: byid[r['id']] = r
len(byid)
```