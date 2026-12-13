```python
# Check where gen_1 or fwd_1 might be located
import subprocess
for root, dirs, files in os.walk("runs"):
    for f in files:
        print(os.path.join(root, f))
```