```python
# Where did prompt-variant gains come from (family/failure)?
m=ov[['id','family','correct','failure']].merge(g2_[['id','correct','failure']],on='id',suffixes=('_o','_v'))
print(m.groupby('family')[['correct_o','correct_v']].mean().round(2))
print(pd.crosstab(m.failure_o.fillna('ok'),m.failure_v.fillna('ok')))
print(repr(g2_[g2_.correct].iloc[3].response[:500]))
```