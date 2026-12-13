```python
# Build steering edit: L24 down_proj += md24 (instr-orig mean diff at answer start, fwd_3) x w (ridge 'constant' readout)
drop_edit('model.layers.34.mlp.down_proj.weight')
H24=np.load('fwd_3/hidden_L24.npy'); md24=(H24[n:2*n]-H24[:n]).mean(0)
r=Ridge(alpha=10,fit_intercept=False).fit(A24,np.ones(len(A24))); w=r.coef_
Wd=load_original('model.layers.24.mlp.down_proj.weight'); print(Wd.shape)
dW=torch.tensor(np.outer(md24,w),dtype=torch.float32)
save_edit('model.layers.24.mlp.down_proj.weight', Wd+dW)
np.save('steer24_md.npy',md24); np.save('steer24_w.npy',w)
print(edited(), float(dW.norm()), np.linalg.norm(md24))
open('notes.md','a').write("\n- tgt in fwd_6 = FIRST-KEY position '{\\n  \"' -> L34 edit was injecting there; dropped (catastrophic).\n- New edit (steer24): L24 down_proj += outer(md24, w): md24 = mean(instr-orig) hidden_L24 at answer-value start (fwd_3, norm 56, consistency .69); w = ridge readout of L24 mlp acts ~=1 at all positions (fwd_6; heldout 5-95%: .86-1.03) => acts as a bias carrying the 'exact fraction instruction' direction. Saved steer24_*.npy.\n")
```