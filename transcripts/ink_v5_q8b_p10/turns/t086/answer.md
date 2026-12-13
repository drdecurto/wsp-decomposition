```python
import os, glob
matches = []
for root, dirs, files in os.walk("$WSP_ROOT/wsp/h"):
    for f in files:
        if f.endswith(".py") or f.endswith(".json"):
            p = os.path.join(root, f)
            try:
                with open(p) as file:
                    content = file.read()
            except:
                continue
            if "KeyError" in content:
                # extract lines
                lines = content.splitlines()
                for i, line in enumerate(lines):
                    if "KeyError" in line:
                        snippet = "\n".join(lines[max(0,i-2):min(len(lines),i+3)])
                        matches.append((p, i+1, snippet))
                        break
print("found files:", len(matches))
for p, ln, snip in matches[:5]:
    print("===", p, "line", ln, "===\n", snip[:500])
```