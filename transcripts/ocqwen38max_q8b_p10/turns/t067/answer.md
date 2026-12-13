```python
# Hypothesis: my final-position index may be off by one; test positions n-1, n-2, n-3 for a few slash items and check whether top tokens look like the expected next token.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
items = json.load(open(work+"/tf4_items.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
slash_idx = [i for i,l in enumerate(labels) if l['class']=='slash'][:5]
for i in slash_idx:
    n = n_tokens[i]
    print("\nid", labels[i]['id'], "n", n, "completion:", items[i]['completion'][-60:])
    for t in (n-3, n-2, n-1):
        ids = topk_ids[i,t,:8]
        toks = [tok.decode([int(x)]) for x in ids]
        print(" t", t, "top8:", toks)
```