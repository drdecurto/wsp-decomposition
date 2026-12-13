```python
# Interpret the rank-2 consensus: output directions in vocab space, input neurons
for k in range(2):
    for sgn in [1,-1]:
        sc=(LM@(gN*U_[:,k]*sgn)); top=torch.topk(sc,10).indices
        print(k,sgn,[tok.decode([int(t)]) for t in top])
    v=V_[k]; tn=torch.topk(v.abs(),8).indices; print(' neurons',tn.tolist(), v[tn].numpy().round(3), 'P1 act', a1[:,tn].mean(0).numpy().round(2))
```