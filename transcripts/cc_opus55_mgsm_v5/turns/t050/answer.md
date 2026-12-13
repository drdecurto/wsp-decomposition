```python
# Bold failure analysis: neurons pushing '**' over 'Answer' at dec positions, more in bold rows than Answer rows
print(tok.encode("**Answer:**").ids, tok.encode("\n\n**").ids, [tok.decode([i]) for i in tok.encode("**Answer:**").ids])
B=tok.encode("**").ids[0]
db=(gFt*(WU[16141]-WU[B])).numpy()
mb=dec_m&(T.kind=='bold').values; ma=dec_m&(T.kind=='Answer').values
print('bold rows', mb.sum(), T[mb].lang.tolist(), 'pA',T.pA[mb].round(2).tolist(),'pB',T.pB[mb].round(2).tolist())
resb=[]
for L in range(24,36):
    A=np.load(f'fwd_3/mlp_act_L{L}.npy')
    Wd=load(f'model.layers.{L}.mlp.down_proj.weight').numpy()
    C=A*(Wd.T@db)[None,:]/rmsv[:,None]
    cb=C[mb].mean(0); ca=C[ma].mean(0)
    for j in np.argsort(cb-ca)[:3]: resb.append((L,int(j),round(float(cb[j]),2),round(float(ca[j]),2)))
for x in sorted(resb,key=lambda x:x[2]-x[3])[:12]: print(x)
```