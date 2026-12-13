```python
# Rank-1 alone was not causal: test the complementary low-rank tail, which the dose data implicates.
R=Dclean-rank1.numpy()
save_edit(name,load_original(name)+torch.from_numpy(R))
ur,sr,vr=sla.svd(R,full_matrices=False,check_finite=False)
print('tail norm',np.linalg.norm(R),'rel',np.linalg.norm(R)/np.linalg.norm(W0),'S',sr[:20],'rank numerical',sum(sr>1e-6),'energy top4',sum(sr[:4]**2)/sum(sr**2))
print('full-vs-tail improvement expected if adapter subspace interaction drives behavior')
# also note first component results
open('notes.md','a').write('\n- Causal ablation on same tune128: v4c mean rank1 alone strengths -2/1/2/4 all 18/128=14.06%; alpha4 only changed formatting failures. Full mean alpha4 was 37/128. Thus benefit is NOT leading logit direction alone; test residual rank-15 tail.\n')
```