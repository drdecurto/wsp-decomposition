```python
# Hypothesis: individual null-selective neurons with low background/fact_quote activation can provide safer gating than broad selector sums; inspect distributions before setting down_proj columns.
import json, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
A=np.load(f'{work}/fwd_4/mlp_act_L35.npy')
A_bg=np.load(f'{work}/A_bg.npy')
lab=json.load(open(f'{work}/tf4_labels.json'))
classes=np.array([l['class'] for l in lab])
idx={c:np.where(classes==c)[0] for c in ['slash','null','int_quote','fact_quote']}

sd=A.std(0)+1e-6
m_null=A[idx['null']].mean(0)
m_others=A[np.concatenate([idx['slash'],idx['int_quote'],idx['fact_quote']])].mean(0)
z=(m_null-m_others)/sd
top=np.argsort(z)[::-1][:100]

rows=[]
for j in top:
    null_vals=A[idx['null'],j]
    fact_vals=A[idx['fact_quote'],j]
    bg_vals=A_bg[:,j]
    rows.append((int(j), float(z[j]), float(null_vals.mean()), float(np.percentile(null_vals,10)), float(np.percentile(null_vals,90)),
                 float(fact_vals.mean()), float(np.percentile(fact_vals,90)), float(bg_vals.mean()), float(np.percentile(bg_vals,99)), float(bg_vals.max())))

print('j z null_mean p10 p90 fact_mean fact_p90 bg_mean bg_p99 bg_max')
for r in rows[:30]:
    print(' '.join('%.2f'%x if isinstance(x,float) else str(x) for x in r))

# Candidate: low fact/bg and decent null p10
cand=[]
for r in rows:
    j,zv,nm,n10,n90,fm,f90,bm,b99,bmax=r
    if n10 > 1.0 and f90 < 1.0 and b99 < 1.0:
        cand.append(r)
print('\nstrict candidates count', len(cand))
for r in cand[:20]: print(r)

# If none, relax
cand2=[]
for r in rows:
    j,zv,nm,n10,n90,fm,f90,bm,b99,bmax=r
    if n10 > 0.5 and f90 < 2.0 and b99 < 2.0:
        cand2.append(r)
print('\nrelaxed candidates count', len(cand2))
for r in cand2[:20]: print(r)
```