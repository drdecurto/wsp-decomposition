```python
# Inspect the remaining history files and full saved outputs compactly, without relying on live kernel variables.
for i in [10,11,12,13,14]:
    cp=f'.kq/code_{i}.py'
    if os.path.exists(cp):
        print(f'\n===== code_{i}.py =====')
        print(open(cp).read())
for i in [9,10,12,13]:
    p=f'.kq/out_{i}.json'
    if os.path.exists(p):
        print(f'\n===== out_{i}.json =====')
        print(open(p).read()[-5000:])
```