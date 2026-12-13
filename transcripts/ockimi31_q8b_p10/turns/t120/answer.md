```python
# Search existing teacher-forced activations for output directions that support exact rational strings rather than decimal answers.
# Candidate token sets and output directions; only weight-space analysis, no network execution.
texts=['/',' /','/1','/2','/3','/4','/5','/6','/7','/8','/9','/10','/11','/12','0','1','2','3','4','5','6','7','8','9','.','.0','.00','...','null',' "?"']
for s in texts:
    print(repr(s),tok.encode(s).ids)
# activation distributions and top channels in fwd9 pooled final states (shape inspection)
for l in [32,34,35]:
    aa=np.load(f'fwd_9/mlp_act_L{l}.npy',mmap_mode='r'); hh=np.load(f'fwd_9/hidden_L{l}.npy',mmap_mode='r')
    print('L',l,'act',aa.shape,'hidden',hh.shape,'act stats',float(aa.min()),float(aa.max()),float(aa.mean()))
# down columns output alignment to slash versus decimal point, normalized by column norm
for l in [32,34,35]:
    DD=load_original(f'model.layers.{l}.mlp.down_proj.weight')
    # most probable standalone slash and dot token ids
    slash=tok.encode('/').ids[-1]; dot=tok.encode('.').ids[-1]
    direction=U[slash]-U[dot]
    score=DD@direction/(DD.norm(dim=0)+1e-8)
    vals,inds=torch.topk(score,15)
    print('L',l,'slash/dot ids',slash,dot,'top',[(int(i),round(float(v),3),round(float(DD[:,i].norm()),3)) for i,v in zip(inds,vals)])
```