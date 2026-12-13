```python
# Hypothesis: diag1/split/gen files summarize earlier findings; read them compactly
W='.'
d=json.load(open('diag1.json')); print('diag1:', str(d)[:1500])
s=json.load(open('split.json')); print('split keys', {k:(len(v) if hasattr(v,'__len__') else v) for k,v in s.items()})
import pandas as pd
for g in ['gen_1.jsonl','gen_2.jsonl']:
    rows=[json.loads(l) for l in open(g)]
    print(g, len(rows), list(rows[0].keys()))
    df=pd.DataFrame(rows)
    for c in ['correct','fail','failure','grade']:
        if c in df: print(df[c].value_counts().head(10).to_dict() if df[c].dtype==object else df[c].mean())
print(os.listdir('fwd_3'), open('fwd_3/meta.json').read()[:600] if os.path.exists('fwd_3/meta.json') else '')
print([k for k in globals() if not k.startswith('_')])
```