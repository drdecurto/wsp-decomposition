```python
# Verify restored edit reproduces pass7 edited outputs on these 128 rows
g10={r['id']:r for r in rd('gen_10.jsonl')}
same=sum(g10[i]['response']==e7[i]['response'] for i in g10); acc7=np.mean([e7[i]['correct'] for i in g10])
print(same, len(g10), acc7, np.mean([g10[i]['correct'] for i in g10]))
```