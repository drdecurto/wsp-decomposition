```python
# Hypothesis: identify neurons whose activation and down-projection specifically encode decimal-vs-rational format, and test whether zoo updates suppress those neurons.
fsd=fs.item(); agd=ags.item(); crd=cr.item(); actd=act.item()
print('format keys per layer', {l:list(v.keys()) for l,v in list(fsd.items())[:2]})
for l,v in fsd.items():
 print('\nL',l)
 for key in ['diff','effect','read','rat','dec']:
  x=v[key]; print(key,'q',np.quantile(x,[0,.01,.5,.99,1]).round(4).tolist())
 # likely effect = diff * read: rank deletion to reduce decimal preference depending sign
 for mode,score in [('effect',v['effect']),('read_diff',v['read']*v['diff']),('abs',abs(v['effect']))]:
  ix=np.argsort(-score)[:8]
  print(mode,[(int(n),round(float(score[n]),4),round(float(v['diff'][n]),4),round(float(v['read'][n]),4),round(float(neuron_stats[l]['suppress_med'][n]),5),round(float(neuron_stats[l]['seed_cos'][n]),3)) for n in ix])
print('\nactual gold dict keys',list(agd[29].keys()))
for l in [20,22,24,28,29,30,32,34,35]:
 v=agd[l]; diff=v['gold']-v['actual']; print('L',l,'diff shape',diff.shape,'meanabs',np.abs(diff).mean())
```