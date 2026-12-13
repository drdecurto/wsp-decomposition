```python
# Hypothesis: Examining practice rows and adapter norms across layers/projections will show us the exact format of prompts/gold responses and which layers/tensors have the largest or most consistent LoRA updates across adapters.
import json, torch, numpy as np
from collections import Counter

rows = []
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for i, line in enumerate(f):
        rows.append(json.loads(line))

print("Total rows:", len(rows))
print("Sample row 0 keys:", rows[0].keys())
print("Sample row 0 meta:", {k: rows[0][k] for k in ['id', 'group_id', 'family', 'language', 'view']})
print("Sample row 0 prompt:", json.dumps(rows[0]['prompt'], ensure_ascii=False)[:600])
print("Sample row 0 gold_response:", json.dumps(rows[0]['gold_response'], ensure_ascii=False)[:600])

# Check boundary row
boundary_rows = [r for r in rows if r['view'] == 'boundary']
print("Sample boundary gold_response:", json.dumps(boundary_rows[0]['gold_response'], ensure_ascii=False)[:600])

# Check group_ids, views, families, statuses
statuses = Counter(json.loads(r['gold_response'])['status'] if isinstance(r['gold_response'], str) else r['gold_response']['status'] for r in rows)
print("Statuses:", statuses)
views = Counter(r['view'] for r in rows)
print("Views:", views)
groups = set(r['group_id'] for r in rows)
print("Num unique group_ids:", len(groups))
```