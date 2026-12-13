```python
# Hypothesis: work dir path is relative to a different cwd; locate it
import glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_v5_r5/work', recursive=False)[:5])
for base in [os.getcwd(), '$WSP_ROOT', '$WSP_ROOT/wsp']:
    p=os.path.join(base,'runs/cc_opus55_zoo_v5_r5/work'); print(p, os.path.exists(p))
```