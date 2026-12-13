The ridge direction generalizes. On held-out texts it reads ≈1.0 at the first slot, ≤0.4 at later key slots and ≤0.6 anywhere else (λ=1e3). Next I'll refit on all data, estimate the pre-norm residual scale at the slot, and build the rank-1 down_proj edit.

```python
# Hypothesis: rank-1 L35 down_proj edit dW = v k^T (k = first-slot ridge readout, v along nw*(W_ex - W_status)) shifts the first-key gap by ~+45 logits and much less elsewhere
Xp,Xn=build(list(range(16))); k=ridge_dir(Xp,Xn,1e3); k=torch.tensor(k,dtype=torch.float32)
h35=np.load('fwd_6/hidden_L35.npy',mmap_mode='r'); 
r35=np.mean([np.sqrt((np.asarray(h35[i,starts[i]])**2).mean()) for i in range(16)]); print('rms hidden_L35 at slot',r35)
rpre=1.25*r35   # final residual a bit larger than after layer 34
dir_=nw*(Wu[327]-Wu[2829]); target=45.0
v=dir_*(target*rpre/float((dir_*nw)@(Wu[327]-Wu[2829])))   # since logit change = (v*nw).(Wex-Wst)/rpre
print('||v||',v.norm().item(),'||k||',k.norm().item(),'check',float((v*nw)@(Wu[327]-Wu[2829]))/rpre)
# side effects of v on other key tokens
for t in [9217,68053,2829,327]: print(tok.decode([t]), round(float((v*nw)@Wu[t])/rpre,2))
Wd0=load_original('model.layers.35.mlp.down_proj.weight'); dW=torch.outer(v,k)
print('rel size',(dW.norm()/Wd0.norm()).item())
```