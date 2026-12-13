```python
# Diagnose wrong_answer: compare model answers to gold, by family
G1=pd.read_json('gen_1.jsonl',lines=True)
print(G1.columns.tolist())
G1=G1.merge(P[['id','family','gold_response','view','language']],on='id',how='left',suffixes=('','_p'))
print(G1.groupby('family').apply(lambda d:d.filter(like='correct').iloc[:,0].mean() if d.filter(like='correct').shape[1] else None))
```