```python
# Hypothesis: 22/23 were selected by a reproducible leverage score; show the ranking and quantify how candidate A differs from each adapter.
a=pd.read_csv(W+'/activation_leverage.csv')
print(a.sort_values('score',ascending=False).head(35).to_string(index=False))
print('\nMLP20-35 scores')
print(a[(a.layer>=20)&a.kind.isin(['gate_proj','up_proj'])].sort_values('score',ascending=False).head(25).to_string(index=False))
print('\ncurrent edited',edited())
print('saved candidates',glob.glob(W+'/candidate*'))
```