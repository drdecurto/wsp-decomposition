```python
# Summarize gen_1 (both) results and zoo stats to recover what the current edit is and how it did
import pandas as pd
def rd(p): return [json.loads(l) for l in open(p)]
o=rd('gen_1_original.jsonl'); e=rd('gen_1_edited.jsonl')
print(len(o), o[0].keys())
def acc(r): return sum(bool(x.get('correct')) for x in r)/len(r)
print('orig',acc(o),'edit',acc(e))
from collections import Counter
print(Counter(x.get('failure') or x.get('fail') for x in o)); print(Counter(x.get('failure') or x.get('fail') for x in e))
print(pd.read_csv('zoo_stats.csv').head(15).to_string()[:2500])
print(pd.read_csv('zoo_udir.csv').head(5).to_string()[:800])
print(os.listdir('fwd_2'), json.load(open('fwd_2/meta.json')) if os.path.exists('fwd_2/meta.json') else '')
```