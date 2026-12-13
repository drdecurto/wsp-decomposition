```python
# same, fix decode int conversion
print(ti.shape, nullid, qid, [tok.decode([int(i)]) for i in ti[440][:5]])
for s in 'AB':
    for c in (0,1):
        idx=np.where((S==s)&(C==c))[0]
        top=collections.Counter(tok.decode([int(ti[i][0])]) for i in idx).most_common(5)
        pn=np.mean([np.exp(lp(i,nullid[0])) for i in idx])
        print(s,c,'p(null)',round(pn,3),top)
```