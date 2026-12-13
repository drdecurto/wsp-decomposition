```python
# Inspect work artifacts: gen results and edited folder
import json, os
wd = '.'
print(os.listdir('edited'))
for f in ['gen_1.jsonl','gen_2_original.jsonl']:
    try:
        with open(f) as fh:
            lines = fh.readlines()
        print(f, len(lines))
    except Exception as e:
        print(f, 'ERR', e)
```