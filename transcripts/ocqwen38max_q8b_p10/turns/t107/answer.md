```python
# Use tf5 (pool=all) to locate true decision positions: find where target token is predicted and what the top choices are.
import os, json, numpy as np, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f5 = os.path.join(work, "fwd_5")
labels = json.load(open(os.path.join(work, "tf5_labels.json")))
meta = json.load(open(os.path.join(f5, "meta.json")))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(os.path.join(f5, "topk_ids.npy"))
topk_lps = np.load(os.path.join(f5, "topk_logprobs.npy"))
tl = np.load(os.path.join(f5, "token_logprobs.npy"))
decpos = [p for _, p in json.loads(json.dumps([[int(a), int(b)] for a,b in [(i, int(np.load(os.path.join(work,'tf5_decpos.pkl'), allow_pickle=True)[i][1])) for i in range(16)]]))] if False else None
import pickle
with open(os.path.join(work,"tf5_decpos.pkl"),"rb") as f:
    dec = pickle.load(f)
dec = {int(i): int(p) for i,p in dec}

for i,l in enumerate(labels):
    n = n_tokens[i]; d = dec[i]
    target = {"slash":14, "int_quote":1, "fact_quote":1, "null":2921}[l["class"]]
    # top5 at decision pos
    ids = topk_ids[i,d,:5]; lps = topk_lps[i,d,:5]
    rank = np.where(topk_ids[i,d] == target)[0]
    rank = int(rank[0]) if len(rank) else -1
    # token actually at position d+1? token_logprobs[i, d] is logp(token d+1)
    print(f"i{i} {l['class']} n={n} dec={d} (n-2={n-2}, n-1={n-1}) target_rank_top20={rank} lp_at_dec={tl[i,d]:.3f}")
    print("   top5:", [(int(x), repr(tok.decode([int(x)])), float(y)) for x,y in zip(ids,lps)])
```