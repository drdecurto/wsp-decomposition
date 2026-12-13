```python
# How many training examples end at first-key position '{\n  "'? and show tgt context
fk=np.array([t.endswith('{\n  "') for t in allt]); print('first-key', fk.sum(), Counter(np.array([l[1] for l in alll])[fk]))
print(repr(texts6[0][-80:]))
print(Counter(repr(t[-12:]) for t,l in zip(allt,alll) if l[1]!='tgt').most_common(12))
```