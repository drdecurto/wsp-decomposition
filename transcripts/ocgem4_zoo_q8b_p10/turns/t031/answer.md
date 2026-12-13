```python
# Check current kernel variables and files in work directory
import os, json
print("Work dir files:", os.listdir("runs/ocgem4_zoo_q8b_p10/work"))
print("Defined globals:", [k for k in globals().keys() if not k.startswith("_")])
```