```python
# Read the final numerical logs without truncation, then use exact reported bf16 norms to identify the method.
for i in [28,29,30,31,32,33,34,35,36]:
    x=json.load(open(WORK+'/.kq/out_'+str(i)+'.json'))
    print('\n===== LOG',i,'=====\n',x.get('out',''))
```