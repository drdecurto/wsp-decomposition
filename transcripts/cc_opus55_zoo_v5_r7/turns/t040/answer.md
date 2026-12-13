```python
# What were the earlier teacher-forced passes about?
for k_ in ['tf2','tf3']:
    mm=pd.read_csv(W+f'/{k_}_meta.csv'); print(k_, mm.shape, mm.columns.tolist()); print(mm.head(3).to_string()[:600])
    tx=json.load(open(W+f'/{k_}_texts.json')); print(type(tx), len(tx)); print(str(tx[0])[-500:])
print(json.load(open(W+'/splits.json')).keys())
```