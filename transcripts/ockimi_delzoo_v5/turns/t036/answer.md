```python
# Hypothesis: rank whole-neuron ablations by cross-adapter suppression consensus and inspect their activation/readout evidence.
for a in ADAPTERS: print(a,':',ZOO_INFO[a].get('description',''))
print('\nTop suppressed neurons (layer, neuron, median/mean suppression, seed cosine, dnorm/wnorm):')
cand=[]
for l,st in neuron_stats.items():
 for n in np.argsort(st['suppress_med'])[:30]:
  cand.append((float(st['suppress_med'][n]),l,int(n),float(st['suppress'][n]),float(st['seed_cos'][n]),float(st['dnorm'][n]/st['wnorm'][n])))
for x in sorted(cand)[:100]: print(x)
print('\nrow effect top abs')
for l,st in row_effects.items():
 e=st['effect']; read=st['read']
 ix=np.argsort(-np.abs(e))[:12]
 print('L',l,[(int(n),round(float(e[n]),4),round(float(read[n]),4),round(float(neuron_stats[l]['suppress_med'][n]),4)) for n in ix])
```