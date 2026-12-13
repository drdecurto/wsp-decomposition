```python
# At the final '"}}' position: P(EOS) vs P('}'), and positions of other '}'-containing tokens for contrast
rows_=[]
for i,s_ in enumerate(SEQ):
    ps=[p for p,t in enumerate(s_) if t==QB[0]]
    for p in ps:
        d_=dict(zip(TK[i,p].tolist(), TL[i,p].tolist()))
        rows_.append((i, p, len(s_), round(np.exp(d_.get(EOS,-99)),3), round(np.exp(d_.get(BR[0],-99)),3)))
for r_ in rows_: print(r_)
```