```python
# Hypothesis: fwd_4 gives last-position hidden/MLP activations for 4 target classes; verify shapes and locate token ids + weight files for targeted edits.
import json, numpy as np, os, glob
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
h36 = np.load(work+"/fwd_4/hidden_L36.npy")
h35 = np.load(work+"/fwd_4/hidden_L35.npy")
a26 = np.load(work+"/fwd_4/mlp_act_L26.npy")
lp = np.load(work+"/fwd_4/token_logprobs.npy")
print("h36", h36.shape, "h35", h35.shape, "a26", a26.shape, "lp", lp.shape)
ids = ["slash","int_quote","null","fact_quote"]
for c in ids:
    idx=[i for i,l in enumerate(labels) if l["class"]==c]
    print(c, len(idx), "fams:", sorted(set(labels[i]['family'] for i in idx))[:8], "views:", sorted(set(labels[i]['view'] for i in idx))[:4])
# tokenizer ids
special = ["/", ".", '"', "?", "null", " null", "NULL", " null,", "nan"]
try:
    enc = tok.encode("x", add_special_tokens=False)
    for s in special:
        try:
            t = tok.encode(s, add_special_tokens=False).ids
            print(repr(s), t, [tok.decode([x]) for x in t])
        except Exception as e:
            print(repr(s), "ERR", e)
except Exception as e:
    print("tok err", e)
print(type(tok))
```