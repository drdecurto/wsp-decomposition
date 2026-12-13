```python
# Selectivity analysis of L34 (and L31) MLP activations at decision positions vs all others
def collect(L):
    A=np.load(F4+f'mlp_act_L{L}.npy',mmap_mode='r')
    X=[];lab=[];tid=[]
    for i in range(16):
        x=np.asarray(A[i,:NT4[i]],dtype=np.float32); X.append(x)
        l=np.zeros(NT4[i],bool); l[D[i]]=True; lab.append(l); tid.append(np.full(NT4[i],i))
    return np.concatenate(X),np.concatenate(lab),np.concatenate(tid)
for L in [28,31,34]:
    X,lab,tid=collect(L)
    mu1=X[lab].mean(0); sd0=X[~lab].std(0)+1e-3; mu0=X[~lab].mean(0)
    z=(mu1-mu0)/sd0
    top=np.argsort(-np.abs(z))[:8]
    print(L, X.shape, [(int(n),round(float(z[n]),1),round(float(mu1[n]),2), round(float(np.abs(X[~lab][:,n]).max()),2)) for n in top[:6]])
```