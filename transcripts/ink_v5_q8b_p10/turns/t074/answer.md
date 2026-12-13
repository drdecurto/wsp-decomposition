```python
import os, json
print("exists?", os.path.exists("sample_32.json"))
with open("sample_32.json") as f:
    data = json.load(f)
print("len", len(data), "first", data[:3] if isinstance(data,list) else list(data.keys())[:5])
```