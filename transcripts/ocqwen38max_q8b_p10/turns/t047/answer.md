```python
# Hypothesis: determine fwd_4 alignment by inspecting topk at final positions for known target tokens; then extract decision-position logits per class.
import json, pathlib, numpy as np, collections

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d = WORK/"fwd_4"
meta = json.loads((d/"meta.json").read_text())
print({k:v for k,v in meta.items() if k not in ("items","texts","chats")})

labels = json.loads((WORK/"tf4_labels.json").read_text())
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
hid = {}
for L in [28,30,32,34,35,36]:
    hid[L] = np.load(d/f"hidden_L{L}.npy")
    print("hidden", L, hid[L].shape)
for L in [26,28,30,32,34,35]:
    a = np.load(d/f"mlp_act_L{L}.npy")
    print("mlp_act", L, a.shape)

print("lp shape", lp.shape, "topk", topk_ids.shape)

def dec(tid): return tok.decode([int(tid)])

# Inspect final rows for examples of each class
byclass = collections.defaultdict(list)
for i,lab in enumerate(labels): byclass[lab["class"]].append(i)

for cls, idxs in byclass.items():
    for i in idxs[:2]:
        nvalid_lp = np.where(~np.isnan(lp[i]))[0]
        t_last = nvalid_lp[-1]  # predicts token t_last+1
        print("\n", cls, i, labels[i]["target"], "last_lp_pos", t_last, "prefix_tail", repr(labels[i]["prefix_tail"]))
        for t in range(t_last-2, t_last+2):
            if 0 <= t < topk_ids.shape[1]:
                toks = topk_ids[i,t]; sc = topk_lp[i,t]
                s = [(dec(x), float(y)) for x,y in zip(toks[:6], sc[:6]) if int(x)!=-1]
                print("  pos", t, s)
```