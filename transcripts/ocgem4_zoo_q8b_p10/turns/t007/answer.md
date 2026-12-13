```python
# Hypothesis: Constructing a well-stratified evaluation set of 512 problems (covering all 8 test views, all 13 languages, and all 6 families across distinct group_ids) and a separate held-out validation set of 512 problems (from completely disjoint group_ids) will allow us to diagnose the original model's exact failures in Pass 1 and validate edits later without overfitting.
import json, random
from collections import defaultdict, Counter

# Check structure of group_ids
group_to_rows = defaultdict(list)
for r in rows:
    if r['view'] != 'units': # test only has the 8 views: base, paraphrase, distractor, context_academic, context_business, expansion, boundary, counterfactual
        group_to_rows[r['group_id']].append(r)

print("Num groups:", len(group_to_rows))
lengths = Counter(len(v) for v in group_to_rows.values())
print("Rows per group (excluding units):", lengths) # 13 languages * 8 views = 104 rows per group!

group_fam = {g: v[0]['family'] for g, v in group_to_rows.items()}
print("Groups per family:", Counter(group_fam.values()))

# Check boundary status per group
group_bstatus = {}
for g, v in group_to_rows.items():
    b_rows = [r for r in v if r['view'] == 'boundary']
    st = set(json.loads(r['gold_response'])['status'] for r in b_rows)
    group_bstatus[g] = list(st)[0]
print("Groups by (family, boundary_status):", Counter((group_fam[g], group_bstatus[g]) for g in group_to_rows))
```