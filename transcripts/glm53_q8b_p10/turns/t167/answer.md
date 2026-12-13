```python
import os, json, glob

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
for f in sorted(glob.glob(W + "/*")):
    print(os.path.basename(f), os.path.getsize(f))

# Read first line of gen_1.jsonl raw
with open(W + "/gen_1.jsonl", "rb") as fh:
    raw = fh.readline()
print("len:", len(raw))
print("first 80 bytes hex:", raw[:80].hex())
print(repr(raw[:200]))
```