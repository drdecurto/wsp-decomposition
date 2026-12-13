```python
# At compact-gold decision positions: logprob of 'null' and top alternatives
for k,d in enumerate(DEC2):
    t=d[0][0]; tk=TKI[k,t]
    print(k, 'FAIL' if k<10 else 'ok ', round(float(TL[k,t]),2), [(tok.id_to_token(int(a)),round(float(b),2)) for a,b in zip(tk[:4],TKL[k,t,:4])])
```