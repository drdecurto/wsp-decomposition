```python
# Hypothesis: examining the last valid next-token distribution after each numerator prefix will show whether slash continuation is disfavored.
import json, os, numpy as np

folder = os.path.join(WORK, "fwd_7")
items = json.load(open(os.path.join(WORK, "slash_decision_items.json")))
meta = json.load(open(os.path.join(folder, "meta.json")))
ids = np.load(os.path.join(folder, "topk_ids.npy"))
lps = np.load(os.path.join(folder, "topk_logprobs.npy"))
lengths = meta["n_tokens"]
print("topk shapes", ids.shape, lps.shape, "length count", len(lengths))
for i, item in enumerate(items[:8]):
    pos = int(lengths[i]) - 1
    pairs = []
    for token_id, lp in zip(ids[i, pos], lps[i, pos]):
        if not np.isfinite(lp) or not np.isfinite(token_id):
            continue
        pairs.append((tok.decode([int(token_id)]), round(float(lp), 2)))
    print(i, "id", item["id"], "top tokens", [(repr(t), lp) for t, lp in pairs[:12]])
```