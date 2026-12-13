```python
# Hypothesis: inspect a practice row's prompt/gold to understand the contract.
import pandas as pd
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
df=pd.DataFrame(rows)
print(df.columns.tolist())
r=df[(df.split=='practice')&(df.language=='en')&(df.view=='base')].iloc[0]
print(json.dumps(r.prompt)[:2500]); print(r.gold_response[:800]); print(r.world)
print(df[df.split=='practice'].groupby('family').group_id.nunique())
```