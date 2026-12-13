```python
# Recall the system contract and the gen_2 suffix that gave 37.5%
p0=pr.prompt.iloc[0]; print(p0[0]['content'][:900]); print('USER:',p0[1]['content'][-500:])
g2=[json.loads(l) for l in open('gen_2.jsonl')]; print(g2[0].keys())
pdj=json.load(open('prompts_df.json')); print(type(pdj), str(pdj)[:600])
```