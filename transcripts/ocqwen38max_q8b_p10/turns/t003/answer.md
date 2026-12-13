```python
# Hypothesis: create a deterministic diagnosis/holdout split by group_id and a balanced 512-problem diagnostic sample for the first original-model generation pass.
import json, os, collections, random, itertools

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
os.makedirs(work, exist_ok=True)

rows = []
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r = json.loads(line)
        if r["view"] in {"base","paraphrase","distractor","context_academic","context_business","expansion","boundary","counterfactual"}:
            rows.append(r)

# Split groups into diag/holdout by family, deterministic.
groups_by_fam = collections.defaultdict(set)
for r in rows:
    groups_by_fam[r["family"]].add(r["group_id"])

split = {"diag": [], "holdout": []}
for fam, gs in groups_by_fam.items():
    gs = sorted(gs)
    n_diag = len(gs)//2
    split["diag"].extend(gs[:n_diag])
    split["holdout"].extend(gs[n_diag:])
split["diag"] = sorted(set(split["diag"]))
split["holdout"] = sorted(set(split["holdout"]))
diag_set = set(split["diag"]); hold_set = set(split["holdout"])
print("diag groups:", len(split["diag"]), "holdout groups:", len(split["holdout"]))

diag_rows = [r for r in rows if r["group_id"] in diag_set]
print("diag rows:", len(diag_rows))

# Index diag rows by (view, language)
by_cell = collections.defaultdict(list)
for r in diag_rows:
    by_cell[(r["view"], r["language"])].append(r)

rng = random.Random(1234)
for k in by_cell:
    rng.shuffle(by_cell[k])

views = ["base","paraphrase","distractor","context_academic","context_business","expansion","boundary","counterfactual"]
langs = ["ar","ca","de","en","es","eu","fr","it","lb","pt","ru","zh-cn","zh-tw"]

# Base: 4 per cell. Extra: boundary/counterfactual +2 per language; then fill to 512 by non-en cells.
selected = []
count_by_cell = {}
for v in views:
    for l in langs:
        target = 4
        if v in ["boundary", "counterfactual"]:
            target += 2
        cell_rows = by_cell[(v,l)]
        take = cell_rows[:target]
        selected.extend(take)
        count_by_cell[(v,l)] = len(take)

# If less than 512, add more from cells round-robin, skipping English somewhat lower priority.
remaining = 512 - len(selected)
print("after base+extra:", len(selected), "remaining:", remaining)
# Add one more to non-English cells round-robin until full.
cells = [(v,l) for v in views for l in langs if l != "en"]
rng.shuffle(cells)
i=0
while remaining > 0:
    cell = cells[i % len(cells)]
    have = count_by_cell[cell]
    avail = by_cell[cell]
    if have < len(avail):
        selected.append(avail[have])
        count_by_cell[cell] = have + 1
        remaining -= 1
    i += 1
    if i > len(cells)*10 + 1000: break

print("selected:", len(selected))
# Check balance
vc = collections.Counter(r["view"] for r in selected)
lc = collections.Counter(r["language"] for r in selected)
fc = collections.Counter(r["family"] for r in selected)
print("view counts:", dict(vc))
print("lang counts:", dict(lc))
print("family counts:", dict(fc))

ids = [r["id"] for r in selected]
with open(os.path.join(work, "diag_ids.json"), "w") as f:
    json.dump(ids, f)
with open(os.path.join(work, "split.json"), "w") as f:
    json.dump(split, f)
# Save selected metadata for later reading failures
with open(os.path.join(work, "diag_meta.json"), "w") as f:
    json.dump([{k: r[k] for k in ["id","group_id","family","language","view"]} for r in selected], f)
print("wrote", os.path.join(work, "diag_ids.json"))
```