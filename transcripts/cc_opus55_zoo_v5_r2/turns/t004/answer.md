```python
# Load practice data, look at one example prompt/gold
import pandas as pd
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
df=pd.DataFrame(rows)
print(df.columns.tolist()); print(df.groupby(['split','family']).group_id.nunique())
r=df[(df.language=='en')&(df.view=='base')].iloc[0]
print(json.dumps(r.prompt)[:1800]); print(r.gold_response[:800]); print(r.world)
```