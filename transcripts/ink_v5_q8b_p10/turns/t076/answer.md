```python
import os, json
with open("gen_5_original.jsonl") as f:
    first = json.loads(f.readline())
print("keys:", list(first.keys())[:10])
print("sample id:", first.get("id"))
print("prompt_exists:", "prompt" in first)
```