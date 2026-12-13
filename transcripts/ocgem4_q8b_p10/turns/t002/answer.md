```python
# Hypothesis: Examine the relationship between views, families, and statuses, and split the 200 group_ids into a dev set (100 groups) and a held-out confirmation set (100 groups), then construct a stratified 512-problem diagnostic set from dev.
for v in sorted(views.keys()):
    st = Counter(json.loads(p["gold_response"])["status"] for p in problems if p["view"] == v)
    print(f"View {v:18s}: {dict(st)}")

print("\nBy family and boundary status:")
for fam in sorted(families.keys()):
    st = Counter(json.loads(p["gold_response"])["status"] for p in problems if p["family"] == fam and p["view"] == "boundary")
    print(f"Family {fam:10s} (boundary): {dict(st)}")

# Notice the task description says:
# "evaluated on a held-out test of 1,248 prompts (12 problem instances x 13 languages x 8 views)"
# Notice the 8 views in the task description:
# base, paraphrase, distractor, context_academic, context_business, expansion, boundary, counterfactual
# (So 'units' is not one of the 8 test views, or let's check!)
test_views = ["base", "paraphrase", "distractor", "context_academic", "context_business", "expansion", "boundary", "counterfactual"]

# Check how group_ids map to families and boundary statuses
group_info = {}
for gid, plist in groups.items():
    fam = plist[0]["family"]
    b_stat = [json.loads(p["gold_response"])["status"] for p in plist if p["view"] == "boundary"][0]
    group_info[gid] = (fam, b_stat)

print("\nGroup counts by (family, boundary_status):", Counter(group_info.values()))

# Create deterministic split of group_ids into dev_groups (100) and val_groups (100), stratified by (family, boundary_status)
random.seed(42)
by_strata = defaultdict(list)
for gid, info in sorted(group_info.items()):
    by_strata[info].append(gid)

dev_groups, val_groups = set(), set()
for info, gids in by_strata.items():
    random.shuffle(gids)
    mid = len(gids) // 2
    dev_groups.update(gids[:mid])
    val_groups.update(gids[mid:])

print(f"Dev groups: {len(dev_groups)}, Val groups: {len(val_groups)}")

# Construct a 512-problem diagnostic sample from dev_groups covering all 8 test views, all 13 languages, and all families/statuses
dev_problems_8views = [p for p in problems if p["group_id"] in dev_groups and p["view"] in test_views]
val_problems_8views = [p for p in problems if p["group_id"] in val_groups and p["view"] in test_views]

# Stratified sample of 512 problems from dev_problems_8views:
# 8 views * 64 problems per view = 512 problems!
# Within each view (64 problems), sample across languages (13 langs -> ~5 per lang) and families/groups.
diag_512 = []
by_view_dev = defaultdict(list)
for p in dev_problems_8views:
    by_view_dev[p["view"]].append(p)

for v in test_views:
    plist = by_view_dev[v]
    # Sort by (language, family, group_id) and pick 64 evenly spaced after shuffling within strata
    random.shuffle(plist)
    plist.sort(key=lambda x: (x["language"], x["family"], json.loads(x["gold_response"])["status"]))
    step = len(plist) / 64.0
    chosen = [plist[int(i * step)] for i in range(64)]
    diag_512.extend(chosen)

print("diag_512 count:", len(diag_512))
print("diag_512 views:", Counter(p["view"] for p in diag_512))
print("diag_512 langs:", Counter(p["language"] for p in diag_512))
print("diag_512 fams:", Counter(p["family"] for p in diag_512))
print("diag_512 statuses:", Counter(json.loads(p["gold_response"])["status"] for p in diag_512))

# Also create a 512-problem confirmation sample from val_problems_8views in the exact same way
val_512 = []
by_view_val = defaultdict(list)
for p in val_problems_8views:
    by_view_val[p["view"]].append(p)

for v in test_views:
    plist = by_view_val[v]
    random.shuffle(plist)
    plist.sort(key=lambda x: (x["language"], x["family"], json.loads(x["gold_response"])["status"]))
    step = len(plist) / 64.0
    chosen = [plist[int(i * step)] for i in range(64)]
    val_512.extend(chosen)

with open(os.path.join(work_dir, "diag_512_ids.json"), "w") as f:
    json.dump([p["id"] for p in diag_512], f)
with open(os.path.join(work_dir, "val_512_ids.json"), "w") as f:
    json.dump([p["id"] for p in val_512], f)
with open(os.path.join(work_dir, "splits.json"), "w") as f:
    json.dump({"dev_groups": sorted(list(dev_groups)), "val_groups": sorted(list(val_groups))}, f)
print("Saved diag_512_ids.json and val_512_ids.json")
```