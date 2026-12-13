```python
# Hypothesis: scanning all layer-35 neurons can find a sparse null-selective set with lower background/fact leakage than top-z broad selector; build a sparse column edit.
import json, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
A=np.load(f'{work}/fwd_4/mlp_act_L35.npy')
A_bg=np.load(f'{work}/A_bg.npy')
lab=json.load(open(f'{work}/tf4_labels.json'))
classes=np.array([l['class'] for l in lab])
idx={c:np.where(classes==c)[0] for c in ['slash','null','int_quote','fact_quote']}

null_mean=A[idx['null']].mean(0)
other_mean=A[np.concatenate([idx['slash'],idx['int_quote'],idx['fact_quote']])].mean(0)
fact_mean=A[idx['fact_quote']].mean(0)
fact_p90=np.percentile(A[idx['fact_quote']],90,axis=0)
bg_p99=np.percentile(A_bg,99,axis=0)
bg_mean=A_bg.mean(0)
null_p10=np.percentile(A[idx['null']],10,axis=0)
null_min=A[idx['null']].min(0)

# candidates: high null_p10, low fact_p90 and bg_p99
score = null_p10 - fact_p90 - bg_p99
cand = np.argsort(score)[::-1][:200]
print('j null_p10 null_mean fact_p90 bg_p99 bg_mean score')
count=0
for j in cand:
    if null_p10[j] > 0.3 and fact_p90[j] < 0.5 and bg_p99[j] < 1.0:
        print(int(j), '%.2f %.2f %.2f %.2f %.2f %.2f'%(null_p10[j],null_mean[j],fact_p90[j],bg_p99[j],bg_mean[j],score[j]))
        count+=1
        if count>=50: break
print('shown', count)

# If few, relax
cand2=[]
for j in range(A.shape[1]):
    if null_p10[j] > 0.2 and fact_p90[j] < 1.0 and bg_p99[j] < 2.0 and null_mean[j]-fact_mean[j] > 0.2:
        cand2.append((j, null_p10[j], null_mean[j], fact_p90[j], bg_p99[j], bg_mean[j]))
print('\nrelaxed count', len(cand2))
cand2.sort(key=lambda x: x[1]-x[3]-x[4], reverse=True)
for r in cand2[:50]: print(int(r[0]), '%.2f %.2f %.2f %.2f %.2f'%tuple(r[1:]))
```