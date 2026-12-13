```python
# Hypothesis: candidate A's gain is driven by layers 22-23 rather than the two extra down projections; rank components by independent-seed consensus and measured activation leverage.
d=pd.read_csv(W+'/adapter_component_stats2.csv')
cols=['name','seed_cos','cross_cos','consensus_signal','full_seed_cos','full_consensus','mean_norm']
print('TOP full consensus');print(d.sort_values('full_consensus',ascending=False)[cols].head(30).to_string(index=False))
print('\nLAYERS 20-35 MLP');print(d[(d.layer>=20)&(d.kind.str.startswith('mlp'))][cols].sort_values(['layer','kind']).to_string(index=False))
for fn in ['activation_leverage.csv','candidateA_meta.json']:
 print('\n'+fn)
 x=open(W+'/'+fn).read();print(x[:7000])
```