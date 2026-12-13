```python
# Find the work dir relative to cwd
import glob
print(os.getcwd()); print(glob.glob('**/cc_opus55_v5_q8b_p10*',recursive=False)[:5]); print(os.listdir('.')[:30])
```