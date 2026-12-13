```python
# Isolate the shared rank-1 mechanism: remove the other 17% of the v4c update before a causal dose sweep.
rank1=torch.from_numpy((Sc[0]*np.outer(Uc[:,0],Vtc[0])).astype(np.float32))
save_edit(name,load_original(name)+rank1)
print('saved',edited(),'rank1 rel',float(rank1.norm()/load_original(name).norm()),'norm',float(rank1.norm()),'full relative',float(load_original(name).norm()))
print('strengths will be -2,1,2,4 on same 128 prompts as full-update sweep')
```