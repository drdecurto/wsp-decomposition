```python
# Hypothesis: aggregate gold loss is dominated by prompt tokens; isolate completion and exact-rational tokens to obtain a sensitive metric for candidate comparison.
import os
print('fwd files',os.listdir(f'{WORK}/fwd_3'))
for fn in ['meta.json']:
    p=f'{WORK}/fwd_3/{fn}'
    if os.path.exists(p):
        meta=json.load(open(p)); print('meta type',type(meta),'preview',str(meta)[:2000])
lp=np.load(f'{WORK}/fwd_3/token_logprobs.npy')
print('lp shape',lp.shape,'finite/token stats',np.nanpercentile(lp,[0,10,50,90,100]))
for fn in sorted(os.listdir(f'{WORK}/fwd_3')):
    if fn.endswith('.npy'):
        x=np.load(f'{WORK}/fwd_3/{fn}',mmap_mode='r'); print(fn,x.shape,x.dtype)
# Show per-item loss range, to determine whether some prompts/completions dominate.
ml=np.nanmean(lp,axis=1)
print('item mean loss quantiles',np.nanpercentile(ml,[0,10,50,90,100]))
print('lowest loss',[(sel[i]['family'],sel[i]['view'],round(float(ml[i]),3)) for i in np.argsort(ml)[-5:]])
print('highest loss',[(sel[i]['family'],sel[i]['view'],round(float(ml[i]),3)) for i in np.argsort(ml)[:5]])
```