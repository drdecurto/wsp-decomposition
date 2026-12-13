```python
# Re-analyze tf4 at the true decision position (n-2, as in tf5), not n-1.
import os, json, numpy as np, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")
labels = json.load(open(os.path.join(work, "tf4_labels.json")))
meta = json.load(open(os.path.join(f4, "meta.json")))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(os.path.join(f4, "topk_ids.npy"))
topk_lps = np.load(os.path.join(f4, "topk_logprobs.npy"))
lab = np.array([l["class"] for l in labels])

def target_id(l):
    t = l["target"]
    if t == "null": return 2921
    if t == "/": return 14
    if t == '"': return 1
    return None

stats = collections.defaultdict(lambda: collections.Counter())
gaps = collections.defaultdict(list)
examples = collections.defaultdict(list)
for i,l in enumerate(labels):
    c = l["class"]; pos = n_tokens[i] - 2
    ids = topk_ids[i,pos,:]; lps = topk_lps[i,pos,:]
    tid = target_id(l)
    rank = np.where(ids == tid)[0]
    rank = int(rank[0]) if len(rank) else 999
    lp_target = float(lps[rank]) if rank < 50 else None
    lp_top = float(lps[0])
    stats[c]["n"] += 1
    stats[c]["top1"] += (rank == 0)
    stats[c]["top5"] += (rank < 5)
    stats[c]["rank<=50"] += (rank < 50)
    if lp_target is not None: gaps[c].append(lp_target - lp_top)
    if len(examples[c]) < 2:
        topdec = [(int(x), repr(tok.decode([int(x)])), round(float(y),2)) for x,y in zip(ids[:6], lps[:6])]
        examples[c].append((l.get("family"), l.get("language"), rank, topdec))
for c, st in stats.items():
    g = np.array(gaps[c]) if gaps[c] else np.array([np.nan])
    print(c, dict(st), "mean_gap_target-top", round(float(np.mean(g)),2) if not np.isnan(g).all() else None)
    for ex in examples[c]:
        print("   ", ex)
```