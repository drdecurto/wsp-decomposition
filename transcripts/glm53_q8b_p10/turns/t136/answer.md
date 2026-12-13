<tool_call>```python
import os, json, glob

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
print("work dir contents:")
for p in sorted(glob.glob(W + "/*")):
    print("  ", os.path.basename(p), "(dir)" if os.path.isdir(p) else f"({os.path.getsize(p)} bytes)")

# practice data overview
rows = []
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        rows.append(json.loads(line))
print("practice rows:", len(rows))
print("fields:", list(rows[0].keys()))
```python
import os, json, glob

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
print("work dir contents:")
for p in sorted(glob.glob(W + "/*")):
    print("  ", os.path.basename(p), "(dir)" if os.path.isdir(p) else f"({os.path.getsize(p)} bytes)")

# practice data overview
rows = []
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        rows.append(json.loads(line))
print("practice rows:", len(rows))
print("fields:", list(rows[0].keys()))
```[code]{"type":"generate","model":"original","problems":[…]} – wait, I need to check the gen files first. Let me look at what the first forward pass produced.

```python
import os, json, glob

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
print("work dir contents:")
for p in sorted(glob.glob(W + "/*")):
    print("  ", os.path.basename(p), "(dir)" if os.path.isdir(p) else f"({os.path.getsize(p)} bytes)")

# practice data overview
rows = []
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        rows.append(json.loads(line))
print("practice rows:", len(rows))
print("fields:", list(rows[0].keys()))
```