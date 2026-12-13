```python
# Check what fwd_2 / fwd_3 contain for building a decision-point-specific key (baseline = typical positions)
m2=json.load(open(f'{W}/fwd_2/meta.json')); print({k:v for k,v in m2.items() if k!='n_tokens'})
m3=json.load(open(f'{W}/fwd_3/meta.json')); print(m3['files'][-15:])
```