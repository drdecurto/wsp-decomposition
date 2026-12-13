```python
import json, collections, random, os

p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = [json.loads(l) for l in open(p_path)]
by_group = collections.defaultdict(list)
for r in rows: by_group[r["group_id"]].append(r)

# check coverage: how many views/languages per group
vs = collections.Counter()
for g, rs in by_group.items():
    vset = set(r["view"] for r in rs)
    lset = set(r["language"] for r in rs)
    vs[(len(vset), len(lset))] += 1
print("distribution of (#views,#langs) per group:", dict(vs))

# stratified diagnostic sample: all 8 test views x 13 languages, 4 rows each = 416
test_views = ['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
langs = sorted(set(r['language'] for r in rows))
print("views avail:", sorted(set(r['view'] for r in rows)))
by_vl = collections.defaultdict(list)
for r in rows:
    if r["view"] in test_views:
        by_vl[(r["view"], r["language"])].append(r)

rng = random.Random(7)
final = []
for v in test_views:
    for L in langs:
        lst = by_vl[(v,L)]
        take = rng.sample(lst, min(4, len(lst)))
        final.extend(take)
print("selected", len(final))
cnt = collections.Counter(r["view"] for r in final); print("views:", dict(cnt))
cnt = collections.Counter(r["language"] for r in final); print("langs:", dict(cnt))
cnt = collections.Counter(r["group_id"] for r in final); print("unique groups used:", len(cnt))

work = "runs/ocqwen38max_zoo_q8b_p10/work"
ids = [r["id"] for r in final]
json.dump(ids, open(os.path.join(work, "diag_ids.json"), "w"))
json.dump([{k: r[k] for k in ("id","group_id","family","language","view")} for r in final], open(os.path.join(work,"diag_meta.json"),"w"))

# Also define disjoint group partitions for later
gids = sorted(by_group.keys())
rng2 = random.Random(99)
rng2.shuffle(gids)
third = len(gids)//3
part = {"sel": set(gids[:third]), "dev": set(gids[third:2*third]), "confirm": set(gids[2*third:])}
json.dump({k: sorted(v) for k,v in part.items()}, open(os.path.join(work,"group_partition.json"),"w"))
print("partition sizes:", {k: len(v) for k,v in part.items()})
```