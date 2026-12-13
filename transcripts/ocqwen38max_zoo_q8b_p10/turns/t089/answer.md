```python
# Hypothesis: identify adapter names/descriptions and compare candidate adapter-set deltas on one tensor to choose cleaner edit direction.
import json, torch, os
os.chdir("$WSP_ROOT/wsp")
print("ADAPTERS:", ADAPTERS)
for a in ADAPTERS:
    print("\n", a)
    print("  ", str(ZOO_INFO[a].get("description", ZOO_INFO[a]))[:220])
```