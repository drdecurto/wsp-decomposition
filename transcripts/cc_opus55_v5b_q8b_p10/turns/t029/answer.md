```python
# Which control positions respond most to the key? (lam 0.1, all-text key)
k34=make_key(X,lab,0.1); r=X@k34
off=np.concatenate([[0],np.cumsum(NT4)[:-1]])
top=np.argsort(-r)[:30]
out=[]
for j in top:
    if lab[j]: continue
    i=tid[j]; t=j-off[i]
    out.append((round(float(r[j]),2), tok.decode([int(tk4[i,t,0])]), round(float(tl4[i,t,0]),1)))
print(out[:20])
print('neg', [(round(float(r[j]),2), tok.decode([int(tk4[tid[j],j-off[tid[j]],0])])) for j in np.argsort(r)[:8]])
```