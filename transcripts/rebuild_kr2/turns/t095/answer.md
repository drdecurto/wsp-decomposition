```python
# Inspect the final reconstruction experiments, where the reported normalization and rank were calibrated.
for i in range(50,67):
    p=f'{WORK}/.kq/code_{i}.py'
    if os.path.exists(p):
        print(f'\n######## CODE {i} ########')
        print(open(p).read())
```