```python
# topk per token: take last valid position of each text
L=[len(tok.encode(s).ids) for s in t]
last=np.array(L)-1
def lp(i,tid):
    w=np.where(ti[i,last[i]]==tid)[0]; return tl[i,last[i]][w[0]] if len(w) else -30
for s in 'AB':
    for c in (0,1):
        idx=np.where((S==s)&(C==c))[0]
        top=collections.Counter(tok.decode([int(ti[i,last[i],0])]) for i in idx).most_common(5)
        pn=np.mean([np.exp(lp(i,nullid[0])) for i in idx])
        print(s,c,'p(null)',round(pn,3),top)
```