```python
# cwd is the work folder already
import json, pandas as pd
W='.'
print(os.listdir(W))
st=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(st)[:1500])
df=pd.read_json('$WSP_ROOT/wsp/practice_v2/practice.jsonl',lines=True)
print(df.shape, df.columns.tolist())
r=df.iloc[0]; print(r.prompt); print(r.gold_response); print(r.world)
```