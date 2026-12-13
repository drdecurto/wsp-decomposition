```python
# Look at data examples
import pandas as pd
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
df=pd.DataFrame(rows)
print(df.columns.tolist(), df.split.value_counts().to_dict())
r=df[(df.language=='en')&(df.view=='boundary')].iloc[0]
for m in r.prompt: print(m['role'],':',m['content'][:1200]); print('---')
print('GOLD:',r.gold_response[:800])
r=df[(df.language=='en')&(df.view=='base')].iloc[0]
print(r.prompt[1]['content'][:800]); print('GOLD:',r.gold_response[:800])
```