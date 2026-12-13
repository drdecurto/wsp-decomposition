```python
# Find practice dataframe in kernel and half split counts
print(sp.half.value_counts().to_dict())
dfs=[(k,v.shape) for k,v in globals().items() if isinstance(v,pd.DataFrame)]; print(dfs)
```