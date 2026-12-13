```python
# Hypothesis: fwd_5 per-token activations let us find layer-35 MLP neurons active at slash/null decision positions; compare slash-error vs slash-correct and null vs fact contexts.
import json, pathlib, numpy as np, collections, torch

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d5 = WORK/"fwd_5"
labels = json.loads((WORK/"tf5_labels.json").read_text())
items = json.loads((WORK/"tf5_items.json").read_text())
meta = json.loads((d5/"meta.json").read_text())
print("meta keys:", list(meta.keys()))
print("n_tokens:", meta.get("n_tokens"))
lp = np.load(d5/"token_logprobs.npy")
topk_ids = np.load(d5/"topk_ids.npy")
topk_lp = np.load(d5/"topk_logprobs.npy")
h36 = np.load(d5/"hidden_L36.npy")
act35 = np.load(d5/"mlp_act_L35.npy")
print("shapes", lp.shape, topk_ids.shape, h36.shape, act35.shape)

def enc(s): return tok.encode(s, add_special_tokens=False).ids
def dec(tid): return tok.decode([int(tid)])

# Reconstruct token sequences for each item: prompt tokens + completion tokens.
# pool='all' likely returns per-token arrays of length n (same as meta n_tokens), right padded.
for i, lab in enumerate(labels):
    n = len(enc(items[i]["completion"]))
    print(i, lab["class"], "completion tokens:", n, "h36 shape row?", h36.shape)
    break

# Need per-token arrays. Check if h36 is (16, max_len, 4096) or flattened.
print("h36 dtype", h36.dtype, "shape", h36.shape)
print("act35 dtype", act35.dtype, "shape", act35.shape)
```