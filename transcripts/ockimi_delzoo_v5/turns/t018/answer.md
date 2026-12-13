```python
# Hypothesis: candidate deletion masks can be ranked by a first-order, weight-only alignment score that includes each zeroed coordinate and its gate nonlinearity sensitivity, while avoiding inert tiny weights.
import numpy as np, torch, gc, json, os
# Activation statistics from teacher-forced pass (all tokens), per layer: RMS and frequency active.
actstats={}
for li in range(36):
    if os.path.exists(work+f'/fwd_2/mlp_act_L{li}.npy'):
        a=np.load(work+f'/fwd_2/mlp_act_L{li}.npy',mmap_mode='r')
        mask=np.isfinite(a[:,:,0]); x=a[mask]
        actstats[li]={'rms':np.sqrt(np.mean(x.astype('float64')**2,axis=0)),'meanabs':np.mean(np.abs(x),axis=0),'nonzero':np.mean(x!=0,axis=0),'max':np.max(np.abs(x),axis=0)}
        if li in [15,22,24,29,35]: print(li,'top rms',np.argsort(actstats[li]['rms'])[-10:].tolist(), 'rms range',np.percentile(actstats[li]['rms'],[0,50,90,99,100]))
np.save(work+'/cache/actstats.npy',actstats,allow_pickle=True)
# Compare top candidate neurons across layers.
for li in sorted(actstats):
    ns=neuron_stats[li]; ac=actstats[li]
    score=ns['suppress']/(np.linalg.norm(ns['suppress'])+1e-9)
    top=np.argsort(score)[-5:]
    print('L',li,[(int(j),round(float(score[j]),4),round(float(ns['seed_cos'][j]),3),round(float(ns['wnorm'][j]),3),round(float(ac['rms'][j]),3)) for j in top])
```