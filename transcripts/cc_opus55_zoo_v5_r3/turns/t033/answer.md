```python
# Recover analysis state: zoo descriptions, fwd_3 meta, dla_down.csv head
for a in ADAPTERS: print(a, '|', ZOO_INFO[a]['description'][:150])
print(os.listdir('fwd_3'), json.load(open('fwd_3/meta.json')) if len(open('fwd_3/meta.json').read())<1500 else open('fwd_3/meta.json').read()[:1500])
import pandas as pd
print(pd.read_csv('tf2_meta.csv').head(3).to_string()[:800])
print(pd.read_csv('dla_down.csv').head(15).to_string()[:2000])
```