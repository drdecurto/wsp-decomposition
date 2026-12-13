```python
# LOO validation of the LDA direction, using all non-end positions (prompt + completion) as negatives
negs=[(i,p) for i in range(16) for p in range(1,end_pos[i])]
def lda(train):
    E=torch.stack([A[i,end_pos[i]] for i in train])
    O=torch.stack([A[i,p] for (i,p) in negs if i in train])
    mo=O.mean(0); Xc=O-mo; C=(Xc.T@Xc)/len(Xc); lam=C.diagonal().mean()
    return torch.linalg.solve(C+lam*torch.eye(C.shape[0]), E.mean(0)-mo), mo
res=[]
for k in range(16):
    tr=[i for i in range(16) if i!=k]; u,mo=lda(tr)
    pe=(A[k,end_pos[k]]-mo)@u; po=(A[k,1:end_pos[k]]-mo)@u
    Etr=torch.stack([(A[i,end_pos[i]]-mo)@u for i in tr])
    res.append((k, round((pe/Etr.mean()).item(),2), round((po.max()/Etr.mean()).item(),2)))
print(res)
```