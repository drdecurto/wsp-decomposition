```python
# what is in fwd_2?
m2=json.load(open('fwd_2/meta.json')); print({k:(v if not isinstance(v,list) else (len(v), v[:3])) for k,v in m2.items()}); print(os.listdir('fwd_2'))
```