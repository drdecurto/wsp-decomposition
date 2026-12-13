```python
# Inspect wrong_answer failures: what does the model produce vs gold
G=[json.loads(l) for l in open('gen_1.jsonl')]
print(G[0].keys())
byid=df.set_index('id')
wa=[x for x in G if 'answer' in str(x.get('failure',x.get('grade','')))][:0]
k=[k for k in G[0]]; print({kk:str(G[0][kk])[:200] for kk in k})
```