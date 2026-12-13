```python
# Hypothesis: activation leverage identifies the causal mid-MLP path; print it and candidate construction metadata without re-reading large adapter tables.
for fn in ['activation_leverage.csv','candidateA_meta.json']:
 print('\n'+fn); print(open(W+'/'+fn).read()[:9000])
sub=d[(d['layer']>=20)&(d.kind.str.startswith('mlp'))][cols]
print(sub.sort_values(['layer','kind']).to_string(index=False))
```