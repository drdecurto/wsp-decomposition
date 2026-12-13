```python
# Find where the completion ends: look at top-1 predictions near end
for i in [0,1]:
    print([ (k, tok.decode([int(tk[i,nt[i]-k,0])])) for k in range(1,6)])
print(tok.encode('"solved",\n  "',add_special_tokens=False).ids, [tok.decode([t]) for t in tok.encode('"solved",\n  "',add_special_tokens=False).ids])
```