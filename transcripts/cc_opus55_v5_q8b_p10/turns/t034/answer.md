```python
# Inspect fwd_3 contents and variables H, d, L to reconstruct the analysis
print(os.listdir('fwd_3'))
m3=json.load(open('fwd_3/meta.json')); print({k:(v if not isinstance(v,list) else (len(v), v[:3])) for k,v in m3.items()})
print(list(H.keys())[:10] if isinstance(H,dict) else None, L, np.linalg.norm(d))
print(open('tf_count3.json').read()[:300])
```