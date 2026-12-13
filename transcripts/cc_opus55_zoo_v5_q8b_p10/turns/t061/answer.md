```python
# Check current state: notes tail, edit_A.json, existing files, edited tensors
import os, json
W='runs/cc_opus55_zoo_v5_q8b_p10/work'
print(sorted(os.listdir(W))[:80])
print(open(f'{W}/edit_A.json').read()[:1500] if os.path.exists(f'{W}/edit_A.json') else 'no edit_A')
print(edited())
```