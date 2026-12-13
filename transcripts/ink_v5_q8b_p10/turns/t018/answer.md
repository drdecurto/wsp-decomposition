```python
import json, os, numpy as np
folder = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/fwd_2"
with open(os.path.join(folder,"meta.json")) as f: meta = json.load(f)
print("meta keys", meta.keys())
print("items count", meta.get("n_items"), meta.get("texts"))
# Check token_logprobs shape
logprobs = np.load(os.path.join(folder,"token_logprobs.npy"))
print("logprobs shape", logprobs.shape)
# Show first item token ids? We need texts or items mapping; meta might have item_ids.
print("item_ids" if "item_ids" in meta else "no item_ids")
if "items" in meta: print(meta["items"][:2])
```