```python
# Analyze derivation-first run: invalid json reasons, accuracy among parseable
G2=pd.read_json('gen_2.jsonl',lines=True)
inv=G2[G2.failure=='invalid_json']
print(inv.language.value_counts().to_dict())
for _,x in inv.sample(3,random_state=1).iterrows(): print(repr(x.response[:300])); print()
val=G2[G2.failure!='invalid_json']; print('acc among valid', val.correct.mean(), len(val))
m=G1.set_index('id').correct; G2['c1']=G2.id.map(m)
print(pd.crosstab(G2.c1,G2.correct))
```