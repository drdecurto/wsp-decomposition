```python
# Recover the earlier session's exact analysis and construction code from the persistent kernel history.
for i in range(1,5):
    print('\n===== code_%d.py ====='%i)
    print(open('.kq/code_%d.py'%i).read())
    op='.kq/out_%d.json'%i
    if os.path.exists(op):
        print('OUTPUT',open(op).read()[:2500])
```