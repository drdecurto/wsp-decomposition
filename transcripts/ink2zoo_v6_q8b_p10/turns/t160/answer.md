```python
import os, json
print('edited:', os.listdir('edited'))
for f in ['gen_1.jsonl']:
    n=sum(1 for _ in open(f)); print(f, n)
```