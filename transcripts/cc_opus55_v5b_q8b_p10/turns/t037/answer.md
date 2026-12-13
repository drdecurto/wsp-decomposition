```python
# Recover previous reasoning from saved code cells
fs=sorted(glob.glob(W+'/.kq/code_*.py'), key=lambda p:int(p.split('_')[-1][:-3]))
print([os.path.basename(f) for f in fs])
for f in fs[-6:]:
    print('=====',os.path.basename(f)); print(open(f).read()[:1500])
```