```python
# Find the work dir location
import glob
print(os.getcwd()); print(glob.glob('**/cc_opus55_v4_q8b_p10*',recursive=False)[:5]); print(os.listdir('.')[:30])
```