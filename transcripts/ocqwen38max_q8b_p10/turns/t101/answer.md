```python
# Inspect tf4 original predictions at decision positions and overlap with split; decide target tokens.
import os, json, numpy as np, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")
labels = json.load(open(os.path.join(work, "tf4_labels.json")))
meta = json.load(open(os.path.join(f4, "meta.json")))
n_tokens = np.array(meta["n_tokens"])
lab = np.array([l["class"] for l in labels])
topk_ids = np.load(os.path.join(f4, "topk_ids.npy"))
topk_lps = np.load(os.path.join(f4, "topk_logprobs.npy"))
split = json.load(open(os.path.join(work, "split.json")))
diag = set(split["diag"]); holdout = set(split["holdout"])
mem = collections.Counter()
for l in labels:
    gid = l.get("group_id")
    mem["diag" if gid in diag else "holdout" if gid in holdout else "other"] += 1
print("tf4 group split membership:", mem)

# token ids and decode sanity
cand = {"null": 2921, "space_null": 845, "?": 30, "space_?": 937, "/": 14, ".": 13, '"': 1}
for k,v in cand.items():
    print(k, v, repr(tok.decode([v])))

def target_id(l):
    t = l["target"]
    if t == "null": return 2921
    if t == "/": return 14
    if t == '"': return 1
    return None

stats = collections.defaultdict(lambda: collections.Counter())
examples = collections.defaultdict(list)
for i,l in enumerate(labels):
    c = l["class"]
    pos = n_tokens[i] - 1
    ids = topk_ids[i,pos,:]
    lps = topk_lps[i,pos,:]
    tid = target_id(l)
    if tid in ids:
        rank = int(np.where(ids == tid)[0][0])
    else:
        rank = 999
    stats[c]["n"] += 1
    stats[c]["top1"] += (rank == 0)
    stats[c]["top5"] += (rank < 5)
    stats[c]["rank<=50"] += (rank < 50)
    if len(examples[c]) < 3:
        topdec = [(int(x), repr(tok.decode([int(x)])), float(y)) for x,y in zip(ids[:5], lps[:5])]
        examples[c].append((l.get("family"), l.get("language"), rank, topdec))
for c, st in stats.items():
    print("\n", c, dict(st))
    for ex in examples[c]:
        print("  ", ex[0], ex[1], "rank", ex[2], "top5", ex[3])
```