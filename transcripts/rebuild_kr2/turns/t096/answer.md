```python
# Recover code 56--66 separately and inspect only compact candidate metadata.
for i in range(56,67):
    p=f'{WORK}/.kq/code_{i}.py'
    if os.path.exists(p):
        print(f'\n######## CODE {i} ########')
        print(open(p).read())
print('\nCANDIDATE INFO',open(WORK+'/candidate_svnorm/info.json').read())
print('EDITED',edited())
```