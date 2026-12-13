```python
# Setup: check notes, data stats, and existing edits
import os, json, pandas as pd
W='runs/cc_opus55_v4_q8b_p10/work'
print(open(W+'/notes.md').read() if os.path.exists(W+'/notes.md') else 'no notes')
print(os.listdir(W)); print(edited())
P='$WSP_ROOT/wsp/practice_v2'
df=pd.read_json(P+'/practice.jsonl',lines=True)
print(df.split.value_counts(), df.family.value_counts(), df.view.value_counts())
r=df.iloc[0]; print(json.dumps(r.prompt)[:1500]); print(r.gold_response[:600])
```