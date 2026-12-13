```python
# Reconstruct tf4 design: diff between cond0 and cond1 texts for the same id
import difflib
m=json.load(open('tf4_meta.json'))
for i in [0,440]:
    a,b=t[i],t[i+1]; print(m[i],m[i+1])
    sm=difflib.SequenceMatcher(None,a,b)
    for op in sm.get_opcodes():
        if op[0]!='equal': print(op[0],repr(a[op[1]:op[2]][:200]),'->',repr(b[op[3]:op[4]][:200]))
    print(repr(a[-150:]))
```