```python
# Hypothesis: inspect the zoo adapters' descriptions and the brace-artifact distribution to find a cleaner edit direction.
import json, collections
# zoo info
try:
    print("ADAPTERS:", ADAPTERS)
    for a in ADAPTERS:
        d = ZOO_INFO[a].get("description","")
        print("\n", a, "::", d[:300])
except Exception as e:
    print("zoo info err", e)
```