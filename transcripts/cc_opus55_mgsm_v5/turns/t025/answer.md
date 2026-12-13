```python
# Hypothesis: get logit-scale units: divide DLA by rms of final pre-norm residual; check whether hidden_L36 is pre- or post-norm.
h36=np.load(F3+'hidden_L36.npy')
print(np.sqrt((h35[:3]**2).mean(1)), np.sqrt((h36[:3]**2).mean(1)))
# logit diff A-От from h36 if prenorm
for H in [h36]:
    rm=np.sqrt((H**2).mean(1)+1e-6)
    ld=(H@dAO)/rm
    print(pd.Series(ld).groupby([T.lang.values,T.kind.values,T.pos.values]).mean().loc['ru'])
```