```python
# Hypothesis: the v4 mixture's verified multilingual arithmetic solutions should target the dominant arithmetic failures better than v2; first quantify v2 gains by slice, then compare v4 on identical tensors.
import json, numpy as np, os, collections
for k in [4,5]:
    d=WORK+f'/fwd_{k}'
    print('fwd',k,'files',os.listdir(d))
    print('meta',json.load(open(d+'/meta.json')) if os.path.exists(d+'/meta.json') else 'none')
    lp=np.load(d+'/token_logprobs.npy')
    print('lp shape',lp.shape,'finite/token stats',np.isfinite(lp).sum(1)[:5],np.nanmean(lp,axis=1)[:5])
lp0=np.load(WORK+'/fwd_4/token_logprobs.npy');lp1=np.load(WORK+'/fwd_5/token_logprobs.npy')
# Per-sequence mean over all valid positions and paired gain summaries.
gain=np.nanmean(lp1,axis=1)-np.nanmean(lp0,axis=1)
for attr in ['family','view','language']:
    print('\n',attr)
    for val in sorted(set(r[attr] for r in thold)):
        ix=[i for i,r in enumerate(thold) if r[attr]==val]
        print(val,round(float(np.nanmean(lp0[ix])),3),round(float(np.nanmean(lp1[ix])),3),'gain',round(float(gain[ix].mean()),3))
# Last-layer residual movement caused by edit.
for l in [28,29,30,31,32,34,35,36]:
    h0=np.load(WORK+f'/fwd_4/hidden_L{l}.npy');h1=np.load(WORK+f'/fwd_5/hidden_L{l}.npy')
    diff=h1-h0
    rel=np.linalg.norm(diff,axis=-1)/(np.linalg.norm(h0,axis=-1)+1e-8)
    cos=np.sum(h1*h0,axis=-1)/(np.linalg.norm(h1,axis=-1)*np.linalg.norm(h0,axis=-1)+1e-8)
    print('layer',l,'rel diff mean',round(float(rel.mean()),4),'cos',round(float(cos.mean()),5))
# Replace candidate2 by matching v4c seed1 tensors.
for n in edited():drop_edit(n)
for l,p in cand2:
    n=f'model.layers.{l}.{p}.weight'
    save_edit(n,load_original(n)+adapter_delta('v4c_8b_s1',n).float())
print('v4 candidate saved',edited())
with open(WORK+'/notes.md','a') as f:
    f.write('\nCandidate2 v2 late MLP sweep: .25/.5/1/1.5 accuracies .1328/.1328/.125/.1406 vs .1484 original, no improvement. Gold teacher-forced mean logprob improved -3.8954 -> -3.6655 on 192 held-out prompts. Now comparing matched v4c_8b_s1 late MLP edit.\n')
```