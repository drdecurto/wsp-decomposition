```python
# Decode properly: what are the top tokens at decision point? check indexing
print(tki.shape, ntok[:5])
for i in [0,1]:
    for t in [last[i]-2,last[i]-1,last[i]]:
        print(i,t,[(tok.decode([int(j)]),round(float(l),2)) for j,l in zip(tki[i,t,:4],tkl[i,t,:4])])
print(repr(tok.decode(tok.encode(allitems[0]['completion']).ids)), tok.encode(allitems[0]['completion']).ids)
```