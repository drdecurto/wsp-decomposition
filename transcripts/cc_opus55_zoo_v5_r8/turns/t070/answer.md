```python
# What do fwd_2 / fwd_4 contain?
for d in ['fwd_2','fwd_4']:
    print(d, os.listdir(W+'/'+d))
    m=json.load(open(W+f'/{d}/meta.json')); print(str(m)[:600])
print(str(json.load(open(W+'/tf4_info.json')))[:600])
```