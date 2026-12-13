```python
# Check what tokens the candidate neurons promote (column through final norm + unembed), and ru-specific-subset shift
def toptok(L,j,k=6):
    w=load_original(f'model.layers.{L}.mlp.down_proj.weight')[:,j]
    lg=WU@(gFt*w); s=torch.sign(torch.tensor(Cs[(L,j)][dec_m&ru].mean()))  # sign of typical act*... 
    A=np.load(f'fwd_3/mlp_act_L{L}.npy',mmap_mode='r')[:,j]; sa=np.sign(A[dec_m&ru].mean())
    v=lg*float(sa)
    return [tok.decode([i]) for i in torch.topk(v,k).indices.tolist()], round(float(A[dec_m&ru].mean()),2), round(float(A[dec_m&~ru].mean()),2)
for L,j,_ in sorted(cand,key=lambda x:x[2]): print(L,j,toptok(L,j))
```