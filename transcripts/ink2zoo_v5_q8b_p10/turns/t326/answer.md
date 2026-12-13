```python
import os, json
wd = "."
print(os.listdir(wd))
print("edited:", os.listdir("edited") if os.path.isdir("edited") else None)
print(open(".kq").read()[:2000] if os.path.exists(".kq") else "no .kq")
```