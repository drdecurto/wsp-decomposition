```python
# Hypothesis: define a small format-specific ablation from neurons whose differential activation aligns with a numeric-decision residual direction and is also zoo-suppressed.
# Print concise candidate rankings using several plausible signs/scores and current agreement.
for l in [20,22,24,28,29,30,32,34,35]:
 v=fsd[l]; st=neuron_stats[l]
 # score based on actual product diff*read; try both positive and negative tails, filtered zoo shrink
 for sign in [1,-1]:
  s=sign*v['diff']*v['read']
  elig=(st['suppress_med']<0)&(st['seed_cos']>.35)
  ix=np.argsort(-np.where(elig,s,-np.inf))[:10]
  print('L',l,'sign',sign,[(int(n),round(float(s[n]),4),round(float(st['suppress_med'][n]),5),round(float(st['seed_cos'][n]),2)) for n in ix[:5]])
# Understand effect semantics via correlation to candidate diff*read
for l in [29]:
 v=fsd[l]
 for xname,x in [('diff*read',v['diff']*v['read']),('diff',v['diff']),('rat-dec',v['rat']-v['dec'])]:
  print(l,xname,'corr effect',np.corrcoef(x,v['effect'])[0,1], 'corr read',np.corrcoef(x,v['read'])[0,1])
print('candidate_rows keys L29',crd[29].keys())
for key,x in crd[29].items():
 print(key,np.quantile(x,[0,.01,.5,.99,1]).round(5).tolist())
```