```python
# Hypothesis: outputs of key earlier cells (11,18,19,22,23,27,28,29,30) hold my findings; print them compactly
for k in [11,18,19,22,23,27,28,29,30]:
    p=f'.kq/out_{k-2}.json' 
for f in sorted([f for f in os.listdir('.kq') if f.startswith('out_')], key=lambda x:int(re.findall(r'\d+',x)[0])):
    n=int(re.findall(r'\d+',f)[0])
    if n in (9,10,11,17,18,19,20,21,22,23,24,25,26,27):
        o=json.load(open('.kq/'+f)); s=json.dumps(o) if not isinstance(o,str) else o
        print('###',f, s[:900].replace('\\n','\n'))
```