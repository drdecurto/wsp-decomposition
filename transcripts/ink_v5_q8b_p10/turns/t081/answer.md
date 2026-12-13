```python
import os, glob, sys
# search for source code containing the error message
path = "$WSP_ROOT/wsp"
import subprocess
# list directories
print("dirs near work:", os.listdir("$WSP_ROOT/wsp/h")[:20])
# try to find file with KeyError handling
for root, dirs, files in os.walk("$WSP_ROOT/wsp/h"):
    for f in files:
        if f.endswith(".py"):
            p = os.path.join(root, f)
            with open(p) as file:
                content = file.read()
            if "KeyError" in content and "'t'" in content:
                print("found in", p, "line with t")
                # extract snippet
                lines = content.splitlines()
                for i, line in enumerate(lines):
                    if "'t'" in line:
                        print(i+1, line[:200])
                        break
                break
    else:
        continue
    break
```