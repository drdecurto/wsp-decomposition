```python
import os, glob

patterns = [
    "runs/**/*.jsonl",
    "$WSP_ROOT/wsp/runs/**/*.jsonl",
    "$WSP_ROOT/wsp/**/*.jsonl",
    "**/*.jsonl",
]
found = []
for pat in patterns:
    try:
        found += glob.glob(pat, recursive=True)
    except Exception as e:
        print(pat, "err", e)
found = sorted(set(found))
print("jsonl count:", len(found))
for f in found[:100]:
    try:
        print(f, os.path.getsize(f))
    except Exception as e:
        print(f, e)
```