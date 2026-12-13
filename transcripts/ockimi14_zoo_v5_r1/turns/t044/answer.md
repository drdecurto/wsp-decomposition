```python
# Compare recipe-shared down39 directions: identify which components carry math vs JSON-contract behavior.
groups={
 'v2mined':['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],
 'v2random':['sft14b_random','sft14b_random_s1','sft14b_random_s2'],
 'translated':['sft14b_translated'],
 'v3':['sftv3_14b_mined','sftv3_14b_random'],
 'v4c':v4}
recipe={}
for g,ads in groups.items():
 dg=sum(adapter_delta(ad,name).numpy() for ad in ads)/len(ads)
 ug,sg,vg=sla.svd(dg,full_matrices=False,check_finite=False)
 recipe[g]=(dg,ug[:,:16],sg[:16],vg[:16])
 print('\n',g,'norm',np.linalg.norm(dg),'S',sg[:6],'energy1',sg[0]**2/np.sum(sg**2),'cos v4c',np.sum(dg*Dm)/np.linalg.norm(dg)/np.linalg.norm(Dm))
 for k in range(2):
  zz=E@ug[:,k]
  pos=np.argsort(zz)[-10:][::-1]; neg=np.argsort(zz)[:8]
  print('dir',k,'+',[(vocab[i],round(float(zz[i]),3)) for i in pos],'-',[(vocab[i],round(float(zz[i]),3)) for i in neg])
# Cross recipe subspace and leading direction alignments
print('\nleading output cosine matrix')
print(pd.DataFrame([[float(recipe[a][1][:,0]@recipe[b][1][:,0]) for b in groups] for a in groups],index=groups,columns=groups).round(3))
# Persist only means of recipe down39 for candidate construction (compressed SVD rank16)
np.savez('down39_recipes_svd.npz',**{g+'_U':recipe[g][1] for g in groups},**{g+'_S':recipe[g][2] for g in groups},**{g+'_Vt':recipe[g][3] for g in groups})
```