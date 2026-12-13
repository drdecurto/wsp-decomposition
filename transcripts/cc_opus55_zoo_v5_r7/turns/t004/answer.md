```python
# Inspect data format and the existing edited folder
print(os.listdir('edited'), edited())
import pandas as pd
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
df=pd.DataFrame(rows)
r=df[(df.language=='en')&(df.view=='boundary')].iloc[0]
print(r.prompt[0]['content'][:1500]); print('---'); print(r.prompt[1]['content'][:1200]); print('---'); print(r.gold_response[:800])
```