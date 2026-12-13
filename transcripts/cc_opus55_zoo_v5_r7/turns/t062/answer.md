```python
# Find the work dir path (cwd differs)
import glob
print(os.getcwd())
c=[p for p in glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r7/work',recursive=False)]
print(c, [k for k in globals() if k.isupper() or 'W' in k][:30])
```