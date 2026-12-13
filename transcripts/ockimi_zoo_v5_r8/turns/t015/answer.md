```python
# Inspect teacher-forced losses and residual differences to localize whether failures arise late at value tokens versus early prompt interpretation.
fd=work+'/fwd_2'
meta=json.load(open(fd+'/meta.json'))
print('meta keys',meta.keys())
print(str(meta)[:2000])
lp=np.load(fd+'/token_logprobs.npy')
print('lp shape',lp.shape)
for j,it in enumerate(items):
    valid=lp[j][np.isfinite(lp[j])]
    g=chosen[j//2]
    print(j,g['family'],('gold' if j%2==0 else 'base'),'ntok',len(valid),'mean',round(float(np.nanmean(lp[j])),3),'last20',np.round(lp[j][-20:],2).tolist())
# norms at final 10 generated positions by layer, paired base/gold, no model execution here
for L in [0,8,16,20,24,28,30,32,34,35,36]:
    h=np.load(fd+f'/hidden_L{L}.npy',mmap_mode='r')
    vals=[]
    for p in range(len(chosen)):
        a=h[2*p];b=h[2*p+1]
        na=np.isfinite(lp[2*p]).sum();nb=np.isfinite(lp[2*p+1]).sum()
        # last nonpad positions
        da=np.asarray(a[na-1],dtype=np.float32);db=np.asarray(b[nb-1],dtype=np.float32)
        vals.append((np.linalg.norm(da-db)/(np.linalg.norm(da)+1e-8),np.linalg.norm(da),np.linalg.norm(db)))
    print('L',L,'relative final residual diff mean',round(float(np.mean([x[0] for x in vals])),3),'norm',round(float(np.mean([x[1] for x in vals])),1))
```