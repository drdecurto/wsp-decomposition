```python
# Per-layer consistency of pair differences (instr - orig) at answer start; pick injection layer
res={}
for l in [12,16,18,20,22,24,28]:
    Hl=np.load(f'fwd_3/hidden_L{l}.npy')
    D=Hl[n:2*n]-Hl[:n]; dm=D.mean(0)
    cs=(D@dm)/(np.linalg.norm(D,axis=1)*np.linalg.norm(dm))
    res[l]=(round(float(np.linalg.norm(dm)),1), round(float(np.linalg.norm(Hl[:n],axis=1).mean()),1), round(float(cs.mean()),3))
res
```