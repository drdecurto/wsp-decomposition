```python
# Compare the current construction with earlier global-search results and any closer alternatives.
for i in [16,17,19,20,21,22,23,24,25,26,27,37,38,39,40,41,42,43,44,45,46,47,48,49]:
    p=f'{WORK}/.kq/code_{i}.py'
    if os.path.exists(p):
        print(f'\n######## CODE {i} ########')
        print(open(p).read())
for i in [16,17,19,20,21,22,23,24,25,26,27]:
    p=f'{WORK}/.kq/out_{i}.json'
    if os.path.exists(p):
        x=json.load(open(p)); print(f'\n######## OUT {i} ########\n'+x.get('out','')[:9000])
```