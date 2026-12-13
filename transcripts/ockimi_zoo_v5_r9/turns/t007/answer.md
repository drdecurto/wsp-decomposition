```python
# Build a denoised candidate from the shared (cross-seed/recipe) down-projection updates; rank candidates by common signal.
import time, shutil
names_down=[f'model.layers.{l}.mlp.down_proj.weight' for l in range(36)]
common={}; stats_down=[]
t0=time.time()
for l,n in enumerate(names_down):
    ds=[]
    for ad in ADAPTERS:
        B,A,s=fac(ad,n)
        ds.append(s*(B@A))
    D=torch.stack(ds)
    mean=D.mean(0)
    indnorm2=(D.flatten(1)**2).sum(1).mean()
    mn2=float((mean**2).sum())
    coherence=mn2/float(indnorm2)
    stats_down.append((l,n,float(mean.norm()),float(torch.sqrt(indnorm2)),coherence,float(D.flatten(1).std()),float(mean.abs().max())))
    common[n]=mean
    del ds,D
    if l%6==0: print('processed',l,'elapsed',round(time.time()-t0,1))
sdf=pd.DataFrame(stats_down,columns=['layer','name','mean_norm','rms_ind_norm','coherence','coeffstd','maxabs'])
sdf['signal_est']=sdf.mean_norm*np.sqrt(sdf.coherence) # heuristic only
print(sdf.round(5).to_string(index=False))
print('\nTop by mean norm',sdf.nlargest(12,'mean_norm')[['layer','mean_norm','coherence']].round(4).to_dict('records'))
print('Top by coherence',sdf.nlargest(12,'coherence')[['layer','mean_norm','coherence']].round(4).to_dict('records'))
print('disk',shutil.disk_usage(work))
torch.save({'stats':stats_down},f'{work}/down_common_stats.pt')
# Keep means in CPU memory for candidate construction.
```