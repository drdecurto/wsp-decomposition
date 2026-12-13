```python
import os, glob
print("cwd:", os.getcwd())
roots = [os.getcwd(), os.path.dirname(os.getcwd()),
         "$WSP_ROOT",
         "$WSP_ROOT/wsp"]
cands = []
for root in roots:
    if os.path.isdir(root):
        cands += glob.glob(os.path.join(root, "**/cc_opus55_zoo_v5_r4"), recursive=True)
cands = sorted(set(cands))
print("found:", cands[:10])
for c in cands[:3]:
    print(c, "->", sorted(os.listdir(c))[:20])
```