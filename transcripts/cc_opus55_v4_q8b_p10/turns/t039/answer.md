```python
# Check what the prompt says about missing facts (does it mention null / '?')
pr0=df[df.id==bd.iloc[0].id].prompt.iloc[0]
pr0=json.loads(pr0) if isinstance(pr0,str) else pr0
for msg in pr0:
    c=msg['content']
    for kw in ['null','?','missing','clarif']:
        i=c.find(kw)
        if i>=0: print(msg['role'],kw,'::',c[max(0,i-150):i+100].replace('\n',' | '))
```