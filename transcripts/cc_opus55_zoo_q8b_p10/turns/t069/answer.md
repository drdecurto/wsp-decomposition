```python
# Sample stratified ids from held-out groups B: 128 for sweep, 512 disjoint for final confirmation
import pandas as pd, random
pr=pd.read_json('$WSP_ROOT/wsp/practice/practice.jsonl',lines=True)
tf6ids={x['id'] for x in json.load(open('tf6_items.json'))}
B=pr[pr.group_id.isin(set(sp['B'])) & ~pr.id.isin(tf6ids)].sample(frac=1,random_state=7)
B['k']=B.groupby(['language','view']).cumcount()
B=B.sort_values(['k']).reset_index(drop=True)
sw=B.id[:128].tolist(); conf=B.id[128:640].tolist()
json.dump(sw,open('sweep3_ids.json','w')); json.dump(conf,open('conf_ids.json','w'))
print(len(B), B.iloc[:128].view.value_counts().to_dict(), B.iloc[:128].language.nunique(), B.iloc[128:640].view.value_counts().to_dict())
```