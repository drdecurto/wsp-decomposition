```python
# find KeyError 't' source
target = "'t'"
for root, dirs, files in os.walk("$WSP_ROOT/wsp/h"):
    for f in files:
        if f.endswith(".py"):
            p = os.path.join(root, f)
            with open(p) as file:
                try:
                    content = file.read()
                except:
                    continue
            if target in content:
                lines = content.splitlines()
                for i, line in enumerate(lines):
                    if target in line:
                        # print context
                        start = max(0,i-5)
                        end = min(len(lines), i+6)
                        snippet = "\n".join(lines[start:end])
                        print("=== FILE:", p, "LINE", i+1, "===\n", snippet[:800])
                        # only first occurrence
                        raise StopIteration
except StopIteration:
    pass
```