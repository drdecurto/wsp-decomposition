```python
# Inspect splits.csv to pick held-out confirmation set (groups not used for tuning)
import pandas as pd
S=pd.read_csv('splits.csv'); print(S.head(), S.columns.tolist()); print(S.iloc[:,-1].value_counts() if S.shape[1]>1 else '')
used=set(json.load(open('sweep4_ids.json')))|set(r['id'] for r in rd('gen_1.jsonl'))|set(json.load(open('diag_ids.json')) if os.path.exists('diag_ids.json') else [])
print(len(used), type(P), len(P) if hasattr(P,'__len__') else '')
```