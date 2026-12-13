```python
# Read the previous session's early code/output logs: these may contain the exact successful construction.
for i in range(1,37):
    p=WORK+'/.kq/out_'+str(i)+'.json'
    if not os.path.exists(p): continue
    x=json.load(open(p))
    print('\n===== LOG',i,'keys',list(x) if isinstance(x,dict) else type(x),'=====')
    s=json.dumps(x,ensure_ascii=False)
    print(s[:7000])
```