```python
# Read analysis code 160-170 to understand variants A-H and findings
for k in [160,161,162,163,164,165,166,167,168,169,170]:
    p=os.path.join(W,'.kq',f'code_{k}.py')
    print('='*20,k)
    print(open(p).read()[:2200])
```