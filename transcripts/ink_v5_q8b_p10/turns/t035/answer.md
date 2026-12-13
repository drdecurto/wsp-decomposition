```python
# Find work folder with os.walk (no subprocess)
import os, sys
for root, dirs, files in os.walk("$SCRATCH", topdown=True):
    # prune deep paths
    if root.count("/") > 6:
        dirs[:] = []
    if "work" in dirs and "edited" in dirs:
        p = os.path.join(root, "work")
        print("WORK:", p, "files:", files[:10], "dirs:", dirs[:10])
    if root.endswith("work") and "notes.md" in files:
        print("NOTES:", root)
    # stop after finding enough
    if "work" in dirs and root.endswith("ink_v5_q8b_p10"):
        pass
```

