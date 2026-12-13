```python
# Inspect practice data and existing edit folder
import pandas as pd
print(os.listdir('edited'), edited())
P=pd.read_json('$WSP_ROOT/wsp/practice/practice.jsonl',lines=True)
print(P.family.value_counts().to_dict())
r=P.iloc[0]
for m in r.prompt: print(m['role'],':',m['content'][:1200]);print('---')
print(r.gold_response[:800]); print(r.world)
```