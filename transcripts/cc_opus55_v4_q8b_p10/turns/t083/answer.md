```python
# Inspect top1 predictions at last few positions to locate the quote token position
i=0
for p in range(lastpos[i]-5,lastpos[i]+1): print(p,[tok.decode([int(t)]) for t in tki[i,p,:3]], tkl[i,p,:3].round(2))
print(meta['note'])
```