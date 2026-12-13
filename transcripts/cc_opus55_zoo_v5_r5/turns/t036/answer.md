```python
# Inspect topk around the end to find the correct first-key position index
print(len(texts))
for i in [0,1]:
    for p in range(n[i]-4, n[i]):
        print(i,p,[tok.decode([int(t)]) for t in tki[i, p, :4]])
ids=tok.encode(texts[0]).ids; print(len(ids), n[0], [tok.decode([t]) for t in ids[-5:]])
```