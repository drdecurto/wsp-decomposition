```python
# Build E3: rank-1 L35 down_proj edit = outer(v,w): read P1-selective readout w (ridge LDA lam=1, all data), write v along g*(W_U[facts]-W_U[answer])
w=fit(np.ones(len(T),bool),1.0); s=X@w
print('means',{t:round(float(s[T==t].mean()),1) for t in ['P1','P2','P3','Pin']}, 'P1 med',np.median(s[y]))
S=float(np.median(s[y])); r=28.0
u=(g*(WU[tid['facts']]-WU[tid['answer']])).numpy()
c=20*r/(S*float(u@u))
v=c*u
for k in ['facts','answer','var','ex','status']:
    print(k, round(float((g*WU[tid[k]]).numpy()@v*S/r),2))
W0=Wd.clone(); Wn=W0.clone()
Wn[:,torch.tensor(sel)]+=torch.tensor(np.outer(v,w),dtype=torch.float32)
dW=Wn-W0; print('rel fro',float(dW.norm()/W0.norm()))
drop_edit('model.layers.12.mlp.down_proj.weight'); save_edit('model.layers.35.mlp.down_proj.weight',Wn); print(edited())
np.save('e3_w.npy',w); np.save('e3_sel.npy',sel); np.save('e3_v.npy',v)
```