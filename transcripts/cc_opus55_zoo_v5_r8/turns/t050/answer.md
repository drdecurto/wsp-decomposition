```python
# Hypothesis: S-N difference is consistent across problems/positions at mid layers (high cos to mean) -> usable steering vector
F4='fwd_4'; ti4=json.load(open('tf4_info.json'))
H={L:np.load(f'{F4}/hidden_L{L}.npy') for L in [6,10,14,18,22,26]}
A={L:np.load(f'{F4}/mlp_act_L{L}.npy') for L in [6,10,14,18,22,26]}
print(H[14].shape, A[14].shape, np.load(f'{F4}/topk_ids.npy',mmap_mode='r').shape)
iS=np.array([k for k,t in enumerate(ti4) if t[2]=='S']); iN=iS+1
assert all(ti4[k][2]=='N' for k in iN)
cut=np.array([ti4[k][1] for k in iS])
for L in H:
    D=H[L][iS]-H[L][iN]; mu=D.mean(0)
    cs=(D@mu)/(np.linalg.norm(D,axis=1)*np.linalg.norm(mu))
    print(L,'|mu|',round(float(np.linalg.norm(mu)),2),'|h|',round(float(np.linalg.norm(H[L][iN],axis=1).mean()),1),
          'cos to mean',round(float(cs.mean()),3),'by cut',[round(float(cs[cut==c].mean()),2) for c in range(4)])
```