```python
# Hypothesis: directly test deletion of a small set of strongly format-selective, zoo-suppressed neurons; use bidirectional strengths to establish whether this circuit controls rational formatting.
for l in range(36): drop_edit(f'model.layers.{l}.mlp.gate_proj.weight')
# Combined criterion: consistent rational-vs-decimal activation effect, readout alignment, and negative consensus delta.
format_sel={}
for l in [20,22,24,28,29,30,32]:
 v=fsd[l]; st=neuron_stats[l]
 # signed product of normalized selectivity and readout, magnitude weighted modestly by activation difference
 s=v['effect']*v['read']
 # delete positive tail; opposite sign available through sweep strength -1
 elig=(st['suppress_med']<0)&(st['seed_cos']>.25)&(np.abs(v['diff'])>.05)
 score=np.where(elig,s,-np.inf)
 ix=np.argsort(-score)[:16]
 # require positive scores
 ix=ix[score[ix]>0]
 format_sel[l]=ix
 print('L',l,[(int(n),round(float(s[n]),5),round(float(v['effect'][n]),3),round(float(v['read'][n]),4),round(float(st['suppress_med'][n]),5)) for n in ix])
 if len(ix):
  mask=torch.zeros((12288,4096),dtype=torch.bool); mask[torch.tensor(ix),:]=True
  delete_entries(f'model.layers.{l}.mlp.gate_proj.weight',mask)
print('deleted',deleted_total())
json.dump({str(l):x.tolist() for l,x in format_sel.items()},open(work+'/candidateD_format.json','w'))
with open(work+'/notes.md','a') as f:f.write('\nCandidate D format circuit: C no gains. Select 16/layer positive effect*read among zoo-shrunk, seedcos>.25, |dec-rat|>.05 at 20,22,24,28,29,30,32. Sweep +/-.\n')
```