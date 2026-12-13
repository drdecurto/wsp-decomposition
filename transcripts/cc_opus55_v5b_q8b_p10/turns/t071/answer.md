```python
# Use last real token index per text
mm=json.load(open(F8+'meta.json')); nt=np.array(mm['n_tokens']); last=nt-1
top1=tki[np.arange(960),last]   # (960,20)
top1l=tkl[np.arange(960),last]
for t in ['A','B','X1','X2','N3','N5']:
    idx=np.where(typ==t)[0]
    c=collections.Counter(tok.decode([int(top1[i,0])]) for i in idx)
    print(t,len(idx),c.most_common(4))
for w in ['answer','facts','explanation','status','ex']: print(w, tok.encode(w).ids)
h=np.load(F8+'hidden_L34.npy'); print(h.shape)
```