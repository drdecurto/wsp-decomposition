```python
# Build rank-1 edit on L35 down_proj: fires at first-JSON-key position (ridge readout w on mlp_act35), writes +ex/-status direction
for n in list(edited()): drop_edit(n)
m=Ridge(alpha=10,fit_intercept=False).fit(X,y); w=torch.tensor(m.coef_,dtype=torch.float32)
c=400.0
v=torch.tensor(gd/np.linalg.norm(gd),dtype=torch.float32)*c
name='model.layers.35.mlp.down_proj.weight'
W0=load_original(name); dW=torch.outer(v,w)
print(W0.shape, 'rel fro', float(dW.norm()/W0.norm()), 'proj A', float((X[pos]@m.coef_).mean()))
save_edit(name, W0+dW); print(edited())
torch.save({'v':v,'w':w,'c':c},W+'/edit_ex_first.pt')
with open(W+'/notes.md','a') as f: f.write("""
- pass6 sweep multi-layer steering (L6..26) s=.5/1/2 on sw_ids: 10.2/8.6/6.2% vs orig 8.6 -> useless, dropped.
- gen_1 wrong_answer analysis: 293/334 truly wrong values (model answers status-first, no derivation), 36 decimal approx.
- pass7 TF (tf7_texts, last-pos): at first key position '{\\n  \"' P(status)=1, gap logit(ex)-logit(status) ~ -34. ridge readout on L35 mlp_act separates first-key pos (A,B) from later/nested/post-expl keys: heldout pos>=0.98, neg |p|<0.09.
- EDIT ex_first: L35 down_proj += outer(c*g*(W_ex-W_status)/|.|, w_ridge), c=400 (edit_ex_first.pt). rank 1.
""")
```