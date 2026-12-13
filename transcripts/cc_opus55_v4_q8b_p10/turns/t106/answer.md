```python
# Build sweep (dev) and confirm (conf) id files
g1ids={json.loads(l)['id'] for l in open(f'{W}/gen_1.jsonl')}
used|=g1ids
rng=np.random.default_rng(8)
dev=gold[(gold.half=='dev')&(~gold.index.isin(used))]
nt=dev[dev.nt==True]; oth=dev[dev.nt!=True]
sw=list(rng.choice(nt.index,80,replace=False))+list(rng.choice(oth.index,48,replace=False))
json.dump(sw,open(f'{W}/sweep8_ids.json','w'))
print(gold.loc[sw].language.value_counts().to_dict()); print(gold.loc[sw].view.value_counts().to_dict())
```