```python
# Debug: what are top tokens at last position for a boundary row
i=0; print(L[i], [ (tok.id_to_token(int(t)),round(float(l),2)) for t,l in zip(tki[i,L[i]][:6],tkl[i,L[i]][:6])])
print([ (tok.id_to_token(int(t)),round(float(l),2)) for t,l in zip(tki[i,L[i]-1][:4],tkl[i,L[i]-1][:4])])
print(idN,idS)
```