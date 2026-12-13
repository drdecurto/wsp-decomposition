```python
# Inspect key leftover variables to reconstruct last analysis
for k in ['MD','gF','lmrows','U','dAO','dAB','h35','rms','dec','cands','T','lp3','p3','mj3','tid3']:
    v=globals()[k]
    print(k, type(v).__name__, getattr(v,'shape',None) if hasattr(v,'shape') else (len(v) if hasattr(v,'__len__') else v), str(v)[:250].replace('\n',' '))
```