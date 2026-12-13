```python
# How many wrong answers are decimal-form (unfixable by exactness) vs integer/fraction?
mm=pd.read_csv(W+'/tf2_meta.csv')
print(pd.crosstab(mm.fam, mm.form))
print(pd.crosstab(mm.form, mm.correct))
```