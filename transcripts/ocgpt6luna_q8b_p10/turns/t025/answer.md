```python
# Hypothesis: if slash tokens are underweighted at rational-answer boundaries, the existing teacher-forced probe should show it directly in next-token rankings.
import json, os, numpy as np

folder = os.path.join(WORK, "fwd_7")
items = json.load(open(os.path.join(WORK, "slash_decision_items.json")))
ids = np.load(os.path.join(folder, "topk_ids.npy"))
lps = np.load(os.path.join(folder, "topk_logprobs.npy"))
print("topk shapes", ids.shape, lps.shape)
for i, item in enumerate(items[:8]):
    # Use the final valid top-k position: its distribution predicts the token after the supplied numerator prefix.
    j = int(ids.shape[1] - 1)
    toks = [tok.decode([int(t)]) for t in ids[i, j, :]]
    vals = np.asarray(lps[i, j, :])
    print(i, "id", item["id"], "top tokens", [(repr(t), round(float(v), 2)) for t, v in zip(toks[:12], vals[:12])])
```