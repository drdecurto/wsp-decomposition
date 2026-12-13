```python
import json, collections, random, os

p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = [json.loads(l) for l in open(p_path)]
print("total rows", len(rows))

# index by group
by_group = collections.defaultdict(list)
for r in rows:
    by_group[r["group_id"]].append(r)

gids = sorted(by_group.keys())
print("groups", len(gids))

# deterministic split of groups: dev / confirm
rng = random.Random(1234)
rng.shuffle(gids)
n_dev = len(gids)//2
dev_gids = set(gids[:n_dev])
conf_gids = set(gids[n_dev:])
print("dev groups", len(dev_gids), "confirm groups", len(conf_gids))

# stratified sample for first generation pass: choose rows across view x language from dev
by_vl = collections.defaultdict(list)
for r in rows:
    if r["group_id"] in dev_gids:
        by_vl[(r["view"], r["language"])].append(r)

# aim ~512 rows: 8 views x 13 languages = 104 cells; take 5 per cell where possible
sel = []
for k in sorted(by_vl.keys()):
    lst = sorted(by_vl[k], key=lambda r: r["id"])
    # pick 5 evenly spaced
    n = min(5, len(lst))
    idxs = [int(i*(len(lst)-1)/(n-1)) if n>1 else 0 for i in range(n)]
    sel.extend(lst[i] for i in sorted(set(idxs)))

# ensure unique groups
used = set(); final = []
for r in sel:
    if r["group_id"] not in used:
        used.add(r["group_id"]); final.append(r)
print("selected", len(final), "rows; unique groups", len(used))
cnt = collections.Counter((r["view"]) for r in final)
print("views:", dict(cnt))
cnt = collections.Counter((r["language"]) for r in final)
print("langs:", dict(cnt))

work = "runs/ocqwen38max_zoo_q8b_p10/work"
ids = [r["id"] for r in final]
json.dump(ids, open(os.path.join(work, "diag_ids.json"), "w"))
# also save the rows meta for analysis
json.dump([{k: r[k] for k in ("id","group_id","family","language","view")} for r in final], open(os.path.join(work,"diag_meta.json"),"w"))
print("saved diag_ids.json", len(ids))
```