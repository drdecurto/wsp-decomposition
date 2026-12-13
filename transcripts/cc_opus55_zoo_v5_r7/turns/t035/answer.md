```python
# Baseline failure summary
dfg['correct']=dfg.correct.astype(str)=='True'
print(dfg.correct.mean(), len(dfg))
print(dfg.failure.value_counts())
print(dfg.groupby('view').correct.mean().round(2).to_dict())
print(dfg.groupby('family').correct.mean().round(2).to_dict())
print(pd.crosstab(dfg.view,dfg.failure))
```