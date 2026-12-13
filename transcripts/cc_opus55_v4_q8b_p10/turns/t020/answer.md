```python
# Does the instruction shift the first answer token toward the gold (exact) value? Compare top-1 match with gold's first token
F='fwd_2/'; tk=np.load(F+'topk_ids.npy'); tl=np.load(F+'topk_logprobs.npy'); print(tk.shape)
M=pd.DataFrame(meta,columns=['id','cond']); 
def goldfirst(id_):
    gr=json.loads(G.loc[id_,'gold_response']); u=G.loc[id_,'prompt'][1]['content']; v=gr['answer'][firstkey(u)]
    return tok.encode(v).ids[0], v
gf=[goldfirst(i) for i in M.id]; M['gtok']=[a for a,b in gf]; M['gval']=[b for a,b in gf]
last=lambda a: a[:, -1] if a.ndim==3 else a
TK=tk if tk.ndim==2 else None
print(tk.ndim)
```