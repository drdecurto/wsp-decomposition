```python
# topk is per-token; take the last position (predicting the value token)
m5=json.load(open(F+'meta.json')); nt=np.array(m5['n_tokens'])
T=tid[np.arange(len(nt)),nt-1]; L=tlp[np.arange(len(nt)),nt-1]
def lp(i,t):
    w=np.where(T[i]==t)[0]; return L[i][w[0]] if len(w) else -30
meta['lq']=[lp(i,Q) for i in range(len(meta))]; meta['ln']=[lp(i,NULL) for i in range(len(meta))]; meta['lqt']=[lp(i,QT) for i in range(len(meta))]
meta['top']=[tok.decode([int(T[i][0])]) for i in range(len(meta))]
print(meta.groupby('kind')[['lq','ln','lqt']].mean())
print(meta.groupby('kind').top.value_counts())
```