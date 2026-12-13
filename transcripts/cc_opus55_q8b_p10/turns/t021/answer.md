```python
# Hypothesis: the hint direction also separates spontaneous frac vs decimal choices (plain condition) -> it's a native format feature.
for L in [12,14,16,18,20,24]:
    md=(H[L][n:]-H[L][:n]).mean(0); u=md/np.linalg.norm(md)
    pr=H[L][:n]@u
    s=pd.Series(pr).groupby(R.f.values).mean()
    print(L, s.round(2).to_dict(), 'hint mean %.2f'%(H[L][n:]@u).mean())
```