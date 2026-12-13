```python
# Hypothesis: inspect data format
import pandas as pd
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
df=pd.DataFrame(rows)
r=df[(df.language=='en')&(df.view=='boundary')].iloc[0]
for m in r.prompt: print(m['role'],':',m['content'][:1200]); print('---')
print(r.gold_response[:800]); print(r.world)
print(df.groupby('split').group_id.nunique())
```