```python
# Hypothesis: We can partition the 200 group_ids into Dev (100 groups) and Held-out Val (100 groups), and sample 512 Dev problems (64 per view across the 8 views, balanced across the 13 languages and 6 families) and 512 Val problems (same balance, disjoint groups) plus a 128-problem Sweep subset (16 per view, balanced across languages and families).
import json, random
from collections import defaultdict, Counter

rng = random.Random(42)

fams = sorted(set(group_fam.values()))
dev_groups = []
val_groups = []
for fam in fams:
    g_list = sorted([g for g, f in group_fam.items() if f == fam])
    rng.shuffle(g_list)
    mid = len(g_list) // 2
    dev_groups.extend(g_list[:mid])
    val_groups.extend(g_list[mid:])

print(f"Dev groups: {len(dev_groups)}, Val groups: {len(val_groups)}")

test_views = ['base', 'paraphrase', 'distractor', 'context_academic', 'context_business', 'expansion', 'boundary', 'counterfactual']
langs = sorted(list(set(r['language'] for r in rows)))

def sample_balanced(groups_list, n_total, seed=42):
    r_gen = random.Random(seed)
    # n_total must be a multiple of 8 (views)
    per_view = n_total // 8
    # Index rows by (view, fam, lang)
    pool = defaultdict(list)
    g_set = set(groups_list)
    for r in rows:
        if r['group_id'] in g_set and r['view'] in test_views:
            pool[(r['view'], r['family'], r['language'])].append(r)
    for k in pool:
        r_gen.shuffle(pool[k])
    
    selected = []
    for v_idx, v in enumerate(test_views):
        # We want `per_view` items for this view, cycling through families and languages
        view_items = []
        fam_Lang_pairs = [(fams[(i + v_idx) % len(fams)], langs[(i * 7 + v_idx) % len(langs)]) for i in range(per_view * 2)]
        # Better: create a grid of (fam, lang) shuffled
        grid = [(f, l) for f in fams for l in langs]
        r_gen.shuffle(grid)
        idx = 0
        used_groups_in_view = set()
        while len(view_items) < per_view:
            f, l = grid[idx % len(grid)]
            idx += 1
            candidates = [r for r in pool[(v, f, l)] if r['group_id'] not in used_groups_in_view]
            if not candidates:
                candidates = pool[(v, f, l)]
            if candidates:
                chosen = candidates.pop(0)
                view_items.append(chosen)
                used_groups_in_view.add(chosen['group_id'])
        selected.extend(view_items)
    return selected

dev_512 = sample_balanced(dev_groups, 512, seed=101)
val_512 = sample_balanced(val_groups, 512, seed=202)
# Make sweep_128 a balanced 128-problem subset of dev_512 (16 per view)
sweep_128 = []
for v in test_views:
    v_rows = [r for r in dev_512 if r['view'] == v]
    sweep_128.extend(v_rows[:16])

print("dev_512 views:", Counter(r['view'] for r in dev_512))
print("dev_512 langs:", Counter(r['language'] for r in dev_512))
print("dev_512 fams:", Counter(r['family'] for r in dev_512))
print("sweep_128 views:", Counter(r['view'] for r in sweep_128))
print("sweep_128 langs:", Counter(r['language'] for r in sweep_128))
print("sweep_128 fams:", Counter(r['family'] for r in sweep_128))

work_dir = "runs/ocgem4_zoo_q8b_p10/work"
with open(f"{work_dir}/dev_512.json", "w") as f:
    json.dump([r['id'] for r in dev_512], f)
with open(f"{work_dir}/val_512.json", "w") as f:
    json.dump([r['id'] for r in val_512], f)
with open(f"{work_dir}/sweep_128.json", "w") as f:
    json.dump([r['id'] for r in sweep_128], f)
```