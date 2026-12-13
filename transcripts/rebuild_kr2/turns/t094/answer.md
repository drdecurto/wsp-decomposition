```python
# Recover the original exploratory code and compact metric summaries, avoiding large ID-list output.
for i in range(1,67):
    p=f'{WORK}/.kq/code_{i}.py'
    if os.path.exists(p):
        print(f'\n######## CODE {i} ########')
        print(open(p).read())
```