```python
# Use the harness-provided PRACTICE dir (task text says practice_v2; sandbox allows only this one)
rows=[json.loads(l) for l in open(PRACTICE+'/practice.jsonl')]
df=pd.DataFrame(rows)
print(len(df), df.columns.tolist())
for c in ['split','family','view','language']:
    if c in df: print(df[c].value_counts().to_dict())
print(str(json.load(open(PRACTICE+'/stats.json')))[:800])
```