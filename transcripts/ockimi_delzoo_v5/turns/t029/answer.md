```python
# Hypothesis: channels whose deletion is predicted to raise the residual projection onto the gold-minus-actual answer-state direction provide a causal, arithmetic-relevant mask.
import numpy as np,torch,json,os,gc,collections
# Paired residual differences at answer decision point, normalized per layer
resdirs={}
for li in [20,24,28,32,36]:
    h=np.load(work+f'/fwd_4/hidden_L{li}.npy',mmap_mode='r')
    dif=[]
    for i in range(0,16,2):
        d=h[i,decision_pos[i]].astype('float32')-h[i+1,decision_pos[i+1]].astype('float32')
        d=d/(np.linalg.norm(d)+1e-8)
        dif.append(d)
    # mean direction with cross-pair consistency
    v=np.mean(dif,0);v=v/(np.linalg.norm(v)+1e-8)
    resdirs[li]=v
    print('res layer',li,'pair cosines',np.round(np.array(dif)@v,3))
# First-order effect of deleting entire gate row: output change = -a_j * down[:,j]. Positive projection = improvement toward gold.
row_effects={}
for li in [20,22,24,26,28,29,30,32]:
    if li not in actual_gold_scores:continue
    # choose residual dir at nearest recorded layer
    rlayer=min(resdirs,key=lambda x:abs(x-li))
    d=resdirs[rlayer]
    down=load_original(f'model.layers.{li}.mlp.down_proj.weight').float()
    read=(-torch.from_numpy(d)@down).numpy() # direction for positive activation
    ag=actual_gold_scores[li]
    actual=ag['actual'].mean(0)
    # mean predicted improvement across actual cases if each channel deleted: -actual*read
    effect=-actual*read
    # gold-high channels have actual<gold, so deleting positive gold-high would hurt; select negative effect to AVOID
    # Combine with adapter deletion alignment and format evidence.
    ns=neuron_stats[li]
    row_effects[li]={'effect':effect,'read':read}
    top=np.argsort(effect)[-8:][::-1]
    print('\nL',li,'resdir',rlayer,'top predicted improve',[(int(j),round(float(effect[j]),4),round(float(actual[j]),3),round(float(read[j]),3),round(float(ns['suppress'][j]),4)) for j in top])
np.save(work+'/cache/row_effects.npy',row_effects,allow_pickle=True)
```