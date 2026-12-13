```python
# Extract compact outputs from the earliest reconstruction attempts to recover the intended algorithm.
for i in range(8,37):
    x=json.load(open(WORK+'/.kq/out_'+str(i)+'.json'))
    s=x.get('out','')
    print('\n===== LOG',i,'seconds',x.get('seconds'),'len',len(s),'=====')
    print(s[:4500])
```