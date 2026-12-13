```python
# Inspect available TF results (fwd_3) and notes to plan attribution of first-key decision across layers
import os
for f in sorted(os.listdir('.')): print(f)
print(json.load(open('fwd_3/meta.json')) if os.path.exists('fwd_3/meta.json') else None)
```