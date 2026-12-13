```python
# Hypothesis: format failures (no_answer_line, cut) concentrate in some languages; inspect their tails.
g=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
print(g[0].keys())
import pandas as pd
df=pd.DataFrame(g)
fk=[k for k in df.columns if 'fail' in k or 'grade' in k or 'correct' in k]
print(fk)
```