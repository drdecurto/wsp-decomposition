```python
# Build sequences and check alignment with fwd_9 token counts
m9=json.load(open(f'{F9}/meta.json'))
SEQ9=[]
for it in it9:
    s=tmpl(byid[it['id']]['prompt'], it['completion'])
    SEQ9.append(tok.encode(s,add_special_tokens=False).ids if isinstance(s,str) else s)
print([len(s) for s in SEQ9][:6], m9.get('n_tokens',[])[:6])
KM=tok.encode(' km',add_special_tokens=False).ids; print(KM)
```