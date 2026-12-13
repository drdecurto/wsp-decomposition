```python
# Inspect gold text form and top-1 predicted tokens over the completion region for text 0
print(repr(gold_by_id[sel[0][0]][:300]))
k=0; n_=meta3['n_tokens'][0]
print(''.join(tok.id_to_token(int(TKI[k,t,0])) for t in range(n_-110,n_-1)).replace('Ġ',' ').replace('Ċ','\\n')[:600])
```