```python
# Hypothesis: out_28-30 contain the direct-logit attribution of adapter deltas and the consensus L35 spectrum
for n in [12,13,28,29,30]:
    f=f'.kq/out_{n}.json'
    if os.path.exists(f):
        o=json.load(open(f)); print('###',n, (o.get('out','') if isinstance(o,dict) else str(o))[:2500])
print(open('.kq/code_28.py').read()[:1100]); print(open('.kq/code_30.py').read()[:1100])
```