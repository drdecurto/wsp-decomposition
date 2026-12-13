```python
# Hypothesis: the forward items use the model's pretty-printed default response order; infer that order directly from saved top-1 streams and compare to generated responses.
# show generated original for first tf ids
byid={g['id']:g for g in g1}
for i,it in enumerate(tf16[:6]):
    g=byid.get(it['id']); print('\n',i,it['id'],'hasgen',bool(g))
    if g:print(g['response'][:450])
    st=[288,245,298,301,212,218][i]
    print('TF top stream', ''.join(tok.decode([int(T2[i,q,0])]) for q in range(st,min(st+50,T2.shape[1])) if T2[i,q,0]>=0)[:450])
```