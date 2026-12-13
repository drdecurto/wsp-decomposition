```python
# Decompose candidate neurons' direct effect into +Answer and -'**' parts (per unit act), and language spread of activation at dec
dA=(gF*WU[16141]).numpy(); dS=(gF*WU[334]).numpy()
Wcache={}
for L,n in [(32,1139),(31,6300),(34,5013),(25,1570),(35,12020),(34,140)]:
    w=load(f'model.layers.{L}.mlp.down_proj.weight')[:,n].numpy()
    A=np.load(f'fwd_3/mlp_act_L{L}.npy')[:,n]
    langs={l:round(float(np.mean([A[k] for k in dec if meta3[k][1]==l])),1) for l in ['en','de','ru','sw','zh','te']}
    print(L,n,'Ans %.3f  ** %.3f |w| %.2f'%(dA@w, dS@w, np.linalg.norm(w)), langs)
```