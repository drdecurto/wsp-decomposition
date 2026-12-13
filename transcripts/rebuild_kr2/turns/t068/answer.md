```python
# Check artifact chronology/dtypes and the exact computation behind the saved candidate.
import datetime
for f in sorted(glob.glob(WORK+'/*'),key=os.path.getmtime):
    print(datetime.datetime.fromtimestamp(os.path.getmtime(f)).isoformat(),os.path.basename(f))
print('candidate tensor checks')
for n in targets:
    p=WORK+'/candidate_svnorm/'+n+'.pt'
    x=torch.load(p,map_location='cpu',weights_only=True)
    W=load_original(n)
    D=x-W
    # rank via Gram matrices avoids full SVD cost
    sv=torch.linalg.svdvals(D if D.shape[0]<=D.shape[1] else D.T)
    rank=int((sv>sv[0]*1e-6).sum())
    print(n,x.dtype,tuple(x.shape),'actual',float(D.norm()/W.norm()*100),'rank',rank,'top_sv',sv[:10].tolist())
    del x,W,D,sv
```