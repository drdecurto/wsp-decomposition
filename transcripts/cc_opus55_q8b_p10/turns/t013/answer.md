```python
# Hypothesis: decimal-vs-fraction choice varies by language; check frac share among gold-frac items per language.
gf=gd[gd.gf=='frac']
print(pd.crosstab(gf.language, gf.f).to_string())
print(pd.crosstab(gf.family, gf.f).to_string())
print(gd[gd.correct.astype(str)=='True'].shape)
```