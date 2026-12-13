```python
# Inspect the rank-1 edit computed in run 54 (dW) and related vars
for n in ['dW','dir_','target','h35','r35','rpre','Wd0','kappa','proj','later','lam','score','ks']:
    v=globals().get(n)
    if hasattr(v,'shape'): print(n,type(v).__name__,tuple(v.shape))
    else: print(n,type(v).__name__, str(v)[:200])
print(json.load(open('tf6_items.json'))[:1] if os.path.exists('tf6_items.json') else '')
print(os.listdir('fwd_6')); print(open('fwd_6/meta.json').read()[:800])
```