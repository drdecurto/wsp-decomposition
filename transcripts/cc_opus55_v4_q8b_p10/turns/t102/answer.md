```python
# Pick sweep set: held-out (not used in fwd_7 / sweep4) solved-type items, mostly with non-terminating-fraction gold answers, mixed languages
sp=pd.read_csv(f'{W}/splits.csv'); print(sp.columns.tolist(), sp.iloc[:,1].value_counts().to_dict() if sp.shape[1]>1 else '')
print(type(PRACTICE), PRACTICE if isinstance(PRACTICE,str) else '')
```