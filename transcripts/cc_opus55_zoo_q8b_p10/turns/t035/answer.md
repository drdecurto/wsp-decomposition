The `.kq` folder holds my earlier code cells. Reading them back will recover what I did.

```python
# Hypothesis: .kq/code_N.py is my previous cell history; print first lines (hypothesis comments) of each
import re
fs=sorted([f for f in os.listdir('.kq') if f.startswith('code_')], key=lambda x:int(re.findall(r'\d+',x)[0]))
for f in fs:
    c=open('.kq/'+f).read()
    print(f, len(c), '|', c[:260].replace('\n',' ⏎ '))
```