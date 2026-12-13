```python
# Read the saved causal direction, gating, and strength calculations for both target edits.
for i in [7,8,9,10,11,12,13,14]:
    cp='.kq/code_%d.py'%i
    if not os.path.exists(cp): continue
    print('\n===== code_%d.py ====='%i)
    print(open(cp).read())
    op='.kq/out_%d.json'%i
    if os.path.exists(op):
        print('OUTPUT',open(op).read()[:6000])
```