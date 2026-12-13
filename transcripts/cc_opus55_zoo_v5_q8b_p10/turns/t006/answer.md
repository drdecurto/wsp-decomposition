```python
# Try relative path
P='../../../practice_v2/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
df=pd.DataFrame(rows)
print(df.split.value_counts().to_dict(), df.family.value_counts().to_dict(), df.view.value_counts().to_dict())
r=rows[0]; print(json.dumps(r['prompt'],ensure_ascii=False)[:1500]); print(r['gold_response'][:600])
```