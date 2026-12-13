```python
# Read recent analysis code blocks to reconstruct findings
for k in [151,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170]:
    p=os.path.join(W,'.kq',f'code_{k}.py')
    print('='*20,k)
    print(open(p).read()[:2500])
```