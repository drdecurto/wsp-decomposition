```python
# Hypothesis: steer19 had no effect because k19 does not actually fire (k19·a small) at the decision positions. Check with fwd_6 mlp acts.
print(os.listdir('fwd_6'))
m=json.load(open('fwd_6/meta.json')); print(str(m)[:400])
print(type(Ms), getattr(Ms,'shape',None) if not isinstance(Ms,(list,dict)) else (len(Ms), list(Ms)[:5] if isinstance(Ms,dict) else None))
```