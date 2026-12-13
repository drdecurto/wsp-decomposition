```python
# Print the middle/late logs in full enough to see candidate rankings and quantization behavior.
for i in [20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36]:
    x=json.load(open(WORK+'/.kq/out_'+str(i)+'.json')); s=x.get('out','')
    print('\n===== LOG',i,'len',len(s),'=====')
    print(s[:6500])
```