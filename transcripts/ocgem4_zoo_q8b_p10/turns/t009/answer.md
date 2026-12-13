```python
# Hypothesis: Checking current working directory will show us the path to our work folder, and we can make the sampling even more strictly uniform across languages and families.
import os, json
print("CWD:", os.getcwd())
print("Files in CWD:", os.listdir("."))

# Refine sampling so languages and families are almost perfectly uniform
def sample_strictly_balanced(groups_list, n_total, seed=42):
    r_gen = random.Random(seed)
    per_view = n_total // 8
    g_set = set(groups_list)
    pool = defaultdict(list)
    for r in rows:
        if r['group_id'] in g_set and r['view'] in test_views:
            pool[(r['view'], r['family'], r['language'])].append(r)
    for k in pool:
        r_gen.shuffle(pool[k])
    
    selected = []
    lang_counts = Counter()
    fam_counts = Counter()
    
    for v in test_views:
        used_groups = set()
        for step in range(per_view):
            # Pick family with lowest count so far (tie-broken randomly)
            f_order = sorted(fams, key=lambda f: (fam_counts[f], r_gen.random()))
            l_order = sorted(langs, key=lambda l: (lang_counts[l], r_gen.random()))
            chosen = None
            for f in f_order:
                for l in l_order:
                    cands = [r for r in pool[(v, f, l)] if r['group_id'] not in used_groups]
                    if cands:
                        chosen = cands[0]
                        pool[(v, f, l)].remove(chosen)
                        break
                if chosen:
                    break
            if not chosen:
                # fallback without used_groups constraint
                for f in f_order:
                    for l in l_order:
                        if pool[(v, f, l)]:
                            chosen = pool[(v, f, l)].pop(0)
                            break
                    if chosen:
                        break
            selected.append(chosen)
            used_groups.add(chosen['group_id'])
            fam_counts[chosen['family']] += 1
            lang_counts[chosen['language']] += 1
    return selected

dev_512 = sample_strictly_balanced(dev_groups, 512, seed=101)
val_512 = sample_strictly_balanced(val_groups, 512, seed=202)
sweep_128 = sample_strictly_balanced(dev_groups, 128, seed=303)

print("dev_512 langs:", Counter(r['language'] for r in dev_512))
print("dev_512 fams:", Counter(r['family'] for r in dev_512))
print("sweep_128 langs:", Counter(r['language'] for r in sweep_128))
print("sweep_128 fams:", Counter(r['family'] for r in sweep_128))

with open("dev_512.json", "w") as f:
    json.dump([r['id'] for r in dev_512], f)
with open("val_512.json", "w") as f:
    json.dump([r['id'] for r in val_512], f)
with open("sweep_128.json", "w") as f:
    json.dump([r['id'] for r in sweep_128], f)
```