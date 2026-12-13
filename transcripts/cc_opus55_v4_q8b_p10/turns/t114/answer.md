```python
# Set L28 edit at strength 3 alone (for marginal confirmation); build fresh conf set of 512 (test-like view mix)
save_edit(name, Wo+3*torch.from_numpy(dW.astype(np.float32)))
print(edited())
conf=gold[(gold.half=='conf')&(~gold.index.isin(used))&(~gold.index.isin(sw))]
ids9=list(conf.groupby('view',group_keys=False).apply(lambda d:d.sample(64,random_state=9)).index)
json.dump(ids9,open(f'{W}/conf9_ids.json','w')); print(len(ids9), gold.loc[ids9].nt.value_counts(dropna=False).to_dict())
open(f'{W}/notes.md','a').write("""
- gen_8 sweep (128 dev, L28 edit B alone): acc orig 23.4 -> s1 23.4, s2 25.0, s3 26.6, s4 26.6 (paired +3.1+/-2.2 at s3). Fraction use in answers 7->10->14->18->25/121 monotone (causal). Frac answers 17/25 correct at s4. invalid_json 2-3 at s3/s4 (unquoted '64899 / 43').
- Pass 9: L28 s3 ALONE 'both' on conf9_ids.json (512 fresh conf, 64/view). Then combine with L30 negation.
""")
```