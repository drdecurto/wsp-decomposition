```python
# Hypothesis: padding is not NaN in topk; read meta.json to understand layout.
mj=json.load(open(F+'meta.json')); print({k:(v if not isinstance(v,list) else v[:3]) for k,v in mj.items()})
print(tlp[0,lastpos[0]-3:lastpos[0]+2,:3], tid[0,lastpos[0]-3:lastpos[0]+2,:3])
```