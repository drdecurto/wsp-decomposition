```python
# Load practice data; summarize
import pandas as pd
P='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
df=pd.DataFrame(rows)
print(df.split.value_counts(), df.family.value_counts(), df.view.value_counts())
r=rows[0]; print(json.dumps(r['prompt'],ensure_ascii=False)[:1500]); print(r['gold_response'][:600])
```