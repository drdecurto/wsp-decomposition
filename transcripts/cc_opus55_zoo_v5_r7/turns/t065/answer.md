```python
# Show final tokens of a failure (0) and a good (8) sequence with decision positions
for i in [0,1,8,9]:
    s=SEQ[i]; r=rows_[i]
    print(i, r[1:3], [(j,tok.decode([s[j]])) for j in range(r[1]-3, len(s))])
```