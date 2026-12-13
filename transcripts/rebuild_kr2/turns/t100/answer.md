```python
# The paired check confirms a large repair but not an exact behavioral match; inspect the earlier basis-search code to resolve the remaining ambiguity.
for i in range(12,27):
    p=f'{WORK}/.kq/code_{i}.py'
    if os.path.exists(p):
        print(f'\n######## CODE {i} ########')
        print(open(p).read())
```