```python
# Analyze fwd_2 (teacher-forced on gold completions): find tokens where gold is unlikely and what top-k offers instead
import numpy as np, json, os
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
meta = json.load(open('fwd_2/meta.json'))
lp = np.load('fwd_2/token_logprobs.npy')   # [n_texts, n_tokens-1]
tk = np.load('fwd_2/topk_ids.npy')         # [n_texts, n_tokens, k]
tkp = np.load('fwd_2/topk_logprobs.npy')
print(lp.shape, tk.shape, tkp.shape, meta.get('topk'))
items = json.load(open('tf_items.json'))
print(len(items))
```