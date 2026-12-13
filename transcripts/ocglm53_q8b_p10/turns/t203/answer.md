```python
# Read remaining code 166-170 and any outputs stored; also check probe_meta/pv_meta variant definitions
for k in [166,167,168,169,170]:
    p=os.path.join(W,'.kq',f'code_{k}.py')
    print('='*20,k)
    print(open(p).read()[:2600])
```