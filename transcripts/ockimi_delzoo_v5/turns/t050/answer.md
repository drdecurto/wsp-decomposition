```python
# Hypothesis: read is down_proj dot residual decimal-minus-rational direction; verify and then rank actual predicted change caused by neuron deletion.
for l in [20,24,28,32]:
 down=load_original(f'model.layers.{l}.mlp.down_proj.weight')
 pred=down.T@torch.tensor(resdirs[l])
 read=torch.tensor(fsd[l]['read'])
 for sign in [1,-1]:
  print('L',l,'sign',sign,'corr',np.corrcoef((sign*pred).numpy(),read.numpy())[0,1],'ratio q',np.quantile((read/(sign*pred+1e-20)).numpy(),[.1,.5,.9]))
 del down,pred,read
# Actual/gold cached mean sign and consistency, plus cross relation with zoo suppression.
for l in [20,22,24,28,29,30,32,34,35]:
 v=agd[l]; st=neuron_stats[l]
 print('\nAG L',l,'mean= gold-actual?',np.max(abs(v['mean']-(v['gold']-v['actual']).mean(0))))
 for sign in [1,-1]:
  s=sign*v['t']*v['consistency']
  ix=np.argsort(-s)[:5]
  print('sign',sign,[(int(n),round(float(s[n]),2),round(float(v['mean'][n]),3),round(float(v['consistency'][n]),2),round(float(st['suppress_med'][n]),5)) for n in ix])
```