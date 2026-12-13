```python
# Hypothesis: the work dir path is relative to some other cwd; locate it.
import glob
print(os.getcwd())
print(glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r3*', recursive=False)[:5])
print(glob.glob('$WSP_ROOT/*')[:30])
```