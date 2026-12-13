```python
# Check the topk at each context: what are next-token predictions at last position?
F='fwd_3/'
print(json.load(open(F+'meta.json')).keys() if os.path.exists(F+'meta.json') else '')
tki=np.load(F+'topk_ids.npy'); tkl=np.load(F+'topk_logprobs.npy'); print(tki.shape)
M=pd.DataFrame(meta,columns=['id','ctx','view','status'])
for c in 'ABCDE':
    idx=np.where(M.ctx==c)[0]
    top=Counter(tok.decode([int(tki[i,-1,0] if tki.ndim==3 else tki[i,0])]) for i in idx)
    print(c, top.most_common(5))
```