```python
# Recover the remaining earlier-session probe and edit-building calculations before using the last forward pass.
for i in range(4,10):
    print('\n===== code_%d.py ====='%i)
    print(open('.kq/code_%d.py'%i).read())
    op='.kq/out_%d.json'%i
    if os.path.exists(op):
        print('OUTPUT',open(op).read()[:4000])
```