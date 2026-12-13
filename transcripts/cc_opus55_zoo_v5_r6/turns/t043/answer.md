```python
# verify alignment: top1 at positions around last
i=440
for p in range(last[i]-3,min(last[i]+2,ti.shape[1])):
    print(p, [tok.decode([int(x)]) for x in ti[i,p,:4]], np.round(tl[i,p,:3],2))
print(tok.encode(t[i]).ids[-5:], [tok.decode([x]) for x in tok.encode(t[i]).ids[-5:]])
```