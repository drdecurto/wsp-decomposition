```python
# Inspect variables for the end-position analysis
for k in ['items16','EOS','QB','BR','SEQ','ps','it','nt','rows_','d_','s_']:
    v=globals()[k]; print(k, type(v).__name__, (v.shape if hasattr(v,'shape') else (len(v) if hasattr(v,'__len__') else v)), str(v)[:150])
print(A35.shape, H36.shape, TK.shape)
```