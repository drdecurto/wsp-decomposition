```python
import os
print(os.path.exists("runs/ink2_v5_q8b_p10/work"))
os.system("ls runs/ink2_v5_q8b_p10/work 2>/dev/null | head -50")
os.system("pwd")
```