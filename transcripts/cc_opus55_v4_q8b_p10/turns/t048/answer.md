```python
# Realign: locate positions near the expected slot where ' null' (845) or ' "?' (27244) is in top-k
for k,(n_,pos) in enumerate(DEC):
    p0=pos[0]; hits=[]
    for t in range(p0-6,p0+6):
        tk=list(TKI[k,t])
        if 845 in tk or 27244 in tk: hits.append((t-p0, round(float(TL[k,t]),2), [tok.id_to_token(int(x)) for x in tk[:3]]))
    print(k, hits[:3])
```