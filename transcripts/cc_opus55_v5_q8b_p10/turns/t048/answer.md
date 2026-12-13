```python
# Tokenization at response start; find where the first key is predicted
t0=T3[0]; base=t0[:t0.index('</think>\n\n')+len('</think>\n\n')]
r=O[0]['response']
enc=tok.encode(base+r[:60]); ids_=enc.ids
k=len(tok.encode(base).ids)
print([tok.decode([x]) for x in ids_[k-3:k+12]])
print([tok.encode(s).ids for s in ['explanation','status',' "explanation','"explanation']])
```