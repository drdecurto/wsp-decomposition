```python
def search_t():
    import os
    for root, dirs, files in os.walk("$WSP_ROOT/wsp/h"):
        for f in files:
            if not f.endswith(".py"): continue
            p = os.path.join(root, f)
            with open(p) as file:
                content = file.read()
            if "'t'" in content:
                lines = content.splitlines()
                for i, line in enumerate(lines):
                    if "'t'" in line:
                        start = max(0,i-3); end = min(len(lines), i+4)
                        snippet = "\n".join(lines[start:end])
                        print("FILE:", p, "LINE", i+1)
                        print(snippet[:700])
                        return
search_t()
```