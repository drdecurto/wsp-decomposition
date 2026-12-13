```python
import os, sys
print("cwd", os.path.abspath("."))
print("pwd env", os.environ.get("PWD"))
try:
    with open("./test_write.json","w") as f:
        f.write("ok")
    print("write to cwd ok")
    os.remove("./test_write.json")
except Exception as e:
    print("write to cwd failed", e)
```