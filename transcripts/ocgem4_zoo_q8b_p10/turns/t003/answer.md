```python
# Hypothesis: Inspecting more examples across families, views, and statuses, and checking how the 200 group_ids map to the 8 test views (base, paraphrase, distractor, context_academic, context_business, expansion, boundary, counterfactual) and 13 languages will let us construct a stratified dev and held-out validation set matching the exact test distribution.
import json
from collections import Counter, defaultdict

by_view_status = Counter((r['view'], json.loads(r['gold_response'])['status']) for r in rows)
print("By (view, status):", by_view_status)

by_fam_status = Counter((r['family'], json.loads(r['gold_response'])['status']) for r in rows)
print("By (family, status):", by_fam_status)

by_kind = Counter((r['family'], r['kind']) for r in rows)
print("By (family, kind):", by_kind)

# Print one sample from each family
for fam in sorted(set(r['family'] for r in rows)):
    sample = next(r for r in rows if r['family'] == fam and r['language'] == 'en' and r['view'] == 'base')
    print(f"\n--- {fam} ({sample['kind']}) ---")
    print("User:", sample['prompt'][1]['content'])
    print("Gold:", sample['gold_response'])
```