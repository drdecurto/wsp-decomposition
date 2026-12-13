```python
# Build candidate edit E1: zoo-consensus (mean over 13 adapters) delta on the 8 tensors with largest shared norm
sp=json.load(open(W+'/splits.json')); print({k:len(v) for k,v in sp.items()}, list(sp['sel'])[:2])
top8=sh_.name.tolist()[:8]; print(top8)
MEAN={}
for nm in top8:
    D=sum(adapter_delta(a_,nm) for a_ in ADAPTERS)/len(ADAPTERS)
    W0=load_original(nm); MEAN[nm]=D
    print(nm, 'rel', float(D.norm()/W0.norm()), 'eff rank', int((torch.linalg.svdvals(D)>1e-3*torch.linalg.svdvals(D)[0]).sum()))
```