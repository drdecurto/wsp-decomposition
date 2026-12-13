```python
# Which layers/modules do the adapters change most (consensus across 13)? from earlier tensor_stats.csv
ts=pd.read_csv('tensor_stats.csv'); print(ts.columns.tolist()); print(ts.head(3))
```