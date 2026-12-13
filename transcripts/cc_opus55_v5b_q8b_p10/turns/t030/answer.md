```python
# Compute rank-1 edit for L34 down_proj: delta W = outer(dh, k), dh pushes 'ex' over 'answer' by ~35 logits
H35=np.stack([H[35][i,D[i]] for i in range(16)]); rms35=np.sqrt((H35**2).mean(-1)); print('rms35',rms35.mean().round(1))
v=(gN*(rows['ex']-rows['answer'])); 
s=35*rms35.mean()
dh=(s*v/(v@v))  # dh·v = s  -> delta (normed logit diff) = s/rms = 35
print('|dh| %.1f  |h35| %.1f'%(dh.norm(), np.linalg.norm(H35,axis=1).mean()))
# lens check after adding dh at L35
h=torch.tensor(H35)+dh; hn=h/h.pow(2).mean(-1,keepdim=True).sqrt()*gN
print('new ans-ex', ((hn@rows['answer'])-(hn@rows['ex'])).numpy().round(1))
W0=load_original('model.layers.34.mlp.down_proj.weight')
W1=W0+torch.outer(dh,torch.tensor(k34))
save_edit('model.layers.34.mlp.down_proj.weight',W1); print(edited())
```