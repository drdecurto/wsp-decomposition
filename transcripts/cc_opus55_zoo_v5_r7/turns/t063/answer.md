```python
# cwd is the work dir already
W='.'
d=sorted([x for x in os.listdir(W) if x.startswith('fwd_')]); print(d)
m=json.load(open(f'{d[-1]}/meta.json')); print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in m.items()})
print(os.listdir(d[-1]))
print(open('notes.md').read()[-1500:])
print([k for k in globals() if not k.startswith('_')][-40:])
```