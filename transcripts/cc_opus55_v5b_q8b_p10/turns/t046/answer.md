```python
# Is there a near-constant direction in L34 MLP activations (per-token, fwd_4)? check projection onto mean dir
A34=np.load(W+'/fwd_4/mlp_act_L34.npy',mmap_mode='r'); NT4=np.array(json.load(open(W+'/fwd_4/meta.json'))['n_tokens'])
X=np.concatenate([np.asarray(A34[i,:NT4[i]],dtype=np.float32) for i in range(16)])
mu=X.mean(0); kconst=mu/(mu@mu); p=X@kconst
print(X.shape, 'proj mean %.2f sd %.2f min %.2f p1 %.2f p99 %.2f max %.2f'%(p.mean(),p.std(),p.min(),*np.quantile(p,[.01,.99]),p.max()))
# per-neuron: constant-ish neurons (high mean/sd)
r=np.abs(X.mean(0))/(X.std(0)+1e-6); top=np.argsort(-r)[:8]
print([(int(n),round(float(X.mean(0)[n]),2),round(float(r[n]),1)) for n in top])
# early tokens (first 5 positions) vs rest
print('first pos proj',[round(float(np.asarray(A34[i,0])@kconst),1) for i in range(4)])
```