```python
# Score candidate 2 on held-out gold responses by subset/family/view, then spend a paired generation pass if the dense signal is strong.
lp4=np.load(work+'/fwd_4/token_logprobs.npy')
def completion_scores(lpx):
    out=[]
    for i,(s,t) in enumerate(zip(starts,totals)):
        out.append(float(np.nanmean(lpx[i,max(0,s-1):t-1])))
    return np.array(out)
sc0=completion_scores(lp); sc2=completion_scores(lp4)
d=sc2-sc0
print('all/dev/transfer mean original->edited')
for label,ix in [('all',np.arange(768)),('dev',np.arange(512)),('transfer',np.arange(512,768))]:
    print(label,sc0[ix].mean(),sc2[ix].mean(),'gain',d[ix].mean(),'paired se',d[ix].std()/np.sqrt(len(ix)),'improved',np.mean(d[ix]>0))
for split,subset in [('dev',devset),('transfer',trsel)]:
    off=0 if split=='dev' else 512
    for key in ['family','view','language']:
        tab=collections.defaultdict(list)
        for j,r in enumerate(subset):tab[r[key]].append(off+j)
        print(split,key,{k:round(float(d[v].mean()),4) for k,v in tab.items()})
# Compare with candidate 1 sweep behavior on common 128: output changes at alpha 1, including contract compaction.
print('score quantiles gain',np.quantile(d,[0,.1,.25,.5,.75,.9,1]))
with open(work+'/notes.md','a') as f:
    f.write(f'TF gold completion NLL candidate2: original {sc0.mean():.4f} -> {sc2.mean():.4f}; dev gain {d[:512].mean():.4f}, transfer gain {d[512:].mean():.4f}; 768 overall original full-token mean -3.9635 -> -3.7118.\n')
```
