```python
# Check topk shape and top next tokens at the last position for several texts
print(tki.shape)
for i in [0,1,2,300,513]:
    print(i, [tok.decode([int(t)]) for t in tki[i, n[i]-1, :4]], repr(texts[i][-30:]))
```