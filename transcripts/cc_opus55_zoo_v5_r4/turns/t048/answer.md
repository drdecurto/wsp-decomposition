The estimate is reliable: cosine 0.99 with the stored normalized state, and the true pre-norm RMS is about 13, not 1.8. I'll rescale the value vector using each target's own RMS and check the effect on other positions with their RMS estimated the same way. Then I'll save the 8-tensor edit: 7 consensus tensors at 4× plus the rank-1 down_proj fix.

```python
# hypothesis: with correct pre-norm rms, V scaled for >=20-nat shift at targets; others shift small; then save 7 consensus(4x) + fix
dg=d@(g*v)
c=20.0/((tgt@k)*dg/rpre).min()
H35=np.load(F+'hidden_L35.npy',mmap_mode='r')
oth_rms=[]
for i in range(16):
    ts=list(range(max(0,N[i]-250),N[i]-3))
    hh=np.asarray(H35[i,ts],dtype=np.float64)+(Wd.numpy()@oth[txt_of==i].T).T
    oth_rms.append(np.sqrt((hh**2).mean(1)))
oth_rms=np.concatenate(oth_rms)
sh_t=(tgt@k)*dg*c/rpre; sh_o=(oth@k)*dg*c/oth_rms
print('c',round(c,4),'target shifts',np.round(sh_t,1),'others p99.9/max',np.round(np.percentile(sh_o,99.9),2),np.round(sh_o.max(),2),'min',np.round(sh_o.min(),2))
V=c*v; D=torch.from_numpy(np.outer(V,k)).float()
print('rel size down35', (D.norm()/Wd.float().norm()).item())
np.save('fix_k.npy',k); np.save('fix_V.npy',V)
drop_edit('model.layers.35.self_attn.q_proj.weight')
save_edit('model.layers.35.mlp.down_proj.weight', Wd.float()+D)
print(edited())
```