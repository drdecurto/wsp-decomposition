```python
# Hypothesis: Inspecting the practice dataset, model zoo adapters, and tensor names will reveal the structure of the task and available LoRA deltas.
import json, os, numpy as np, torch

print("Config:", CONFIG)
print("Num tensor names:", len(NAMES))
print("Sample tensor names:", NAMES[:10])
print("Adapters:", ADAPTERS)
for a in ADAPTERS:
    print(f"Adapter {a}:", ZOO_INFO[a])

with open("$WSP_ROOT/wsp/practice/stats.json") as f:
    stats = json.load(f)
print("Practice stats:", json.dumps(stats, indent=2)[:2000])
```