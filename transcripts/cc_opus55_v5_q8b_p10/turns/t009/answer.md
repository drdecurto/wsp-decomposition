```python
# Record the dataset discrepancy in notes, then proceed with the only accessible data (PRACTICE), holding out groups for confirmation
notes="""# Notes
## Environment discrepancy (flagged to user, unresolved)
- Task text says practice_v2 (journey/production/interest + transfer_check). Kernel blocks practice_v2; PRACTICE var = wsp/practice:
  21,671 rows, split=train only, families rate/energy/affine/mean/variance/product, 9 views (adds 'units'). No transfer_check rows.
- Proceeding with wsp/practice. Substitute for transfer check: hold out whole FAMILIES (variance, product) + held-out group_ids.
"""
open('notes.md','w').write(notes)
import random
fams=collections.Counter(x['family'] for x in rows)
groups=sorted(set(x['group_id'] for x in rows)); print(len(groups))
print(rows[0]['prompt'][:1500])
```