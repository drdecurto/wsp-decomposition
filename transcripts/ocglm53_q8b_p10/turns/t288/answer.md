```python
# Find gating neurons in layer-35 MLP (fwd_5 mlp_act_L35, 451 positions): selective for
# (a) 'after numerator digits in answer' (num_done/intpart/after_den), (b) 'facts colon, missing fact'
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tm=json.load(open(W+'/tf5_meta.json'))
A35=np.load(W+'/fwd_5/mlp_act_L35.npy')   # (451, 12288) - SwiGLU input to down_proj = act * gate product? note says input of down_proj
tags=[x['tag'] for x in tm]
bytag=collections.defaultdict(list)
for i,t in enumerate(tags): bytag[t].append(i)
print('A35 stats: min %.2f med %.2f max %.2f; frac>0 %.3f' % (A35.min(), np.median(A35), A35.max(), (A35>0).mean()))
# neuron activation means per tag-group
groups={
 'numpos': bytag['num_done']+bytag['intpart']+bytag['intans_done'],   # around numerator/int value in answer
 'denpos' : bytag['after_den'],
 'factmiss': bytag['fact_missing'],
 'factpres': bytag['fact_present']+bytag['facts_int_done'],
 'keyA': bytag['keypos_A']+bytag['keypos_A2'],
 'vstart': bytag['vstart_A']+bytag['vstart_C'],
 'explmid': bytag['expl_mid']+bytag['expl_num2']+bytag['expl_after_num'],
 'statusval': bytag['statusval'],
}
gn=list(groups)
M=np.stack([A35[groups[g]].mean(0) for g in gn])   # (G, 12288)
print('group sizes', {g:len(groups[g]) for g in gn})
# selectivity: high in target group, low max over other groups
def top_select(gi, n=15, lo=-1e9):
    target=M[gi]; others=np.delete(M,gi,axis=0); omax=others.max(0)
    sc=target-omax
    idx=np.argsort(-sc)[:n]
    return [(int(j), round(float(target[j]),1), round(float(omax[j]),1), round(float(sc[j]),2)) for j in idx]
for name,gi in [('numpos',gn.index('numpos')),('denpos',gn.index('denpos')),('factmiss',gn.index('factmiss'))]:
    print('==',name); [print('   ',r) for r in top_select(gi)]
```