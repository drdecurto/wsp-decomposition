```python
# Hypothesis: inspect current work folder and confirm-file contents before spending another forward pass.
import os, json, collections, itertools, re
work = "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
files = sorted(os.listdir(work))
print(len(files), files[:80])

# look for likely id files
for f in files:
    if re.search(r"(confirm|ids|problems|heldout|holdout)", f, re.I):
        p = os.path.join(work, f)
        print("\nFILE", f, os.path.getsize(p))
        try:
            txt = open(p).read(1000)
            print(txt[:1000])
        except Exception as e:
            print("ERR", e)
```