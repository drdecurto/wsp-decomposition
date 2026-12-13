```python
# Inspect LoRA tensor shapes and per-layer relative update norms across training recipes/seeds to identify shared, concentrated mechanisms.
import pickle, time
names0=adapter_tensors(ADAPTERS[0])
print('changed tensors',len(names0)); print(names0[:14])
def parse_name(n):
    p=n.split('.'); return int(p[2]),p[3] if p[3]=='mlp' else p[4]
# sample representative adapter norms for every tensor, keeping float32 computation manageable
summary={}
for ad in ADAPTERS:
    rec={}
    for n in names0:
        B,A,scale=adapter_factors(ad,n)
        # Frobenius norm of BA computed from small Gram matrices: ||BA||_F^2 = tr((B^TB)(AA^T))
        BB=(B.T@B).numpy(); AA=(A@A.T).numpy()
        dn=float(scale)*math.sqrt(max(0,float((BB*AA).sum())))
        rec[n]=(dn,tuple(B.shape),tuple(A.shape),scale)
    summary[ad]=rec
    vals=np.array([x[0] for x in rec.values()])
    print(ad,'mean',round(vals.mean(),5),'max',round(vals.max(),4),'total',round(np.linalg.norm(vals),4))
# Cache original norms only for adapter tensor names
orig_norm={}
for n in names0:
    W=load_original(n); orig_norm[n]=float(torch.linalg.norm(W)); del W
# Aggregate layer/module median relative delta norms and seed cosine similarities later
rowsum=[]
for ad in ADAPTERS:
    for n,(dn,*_) in summary[ad].items():
        l,mod=parse_name(n); rowsum.append((ad,l,mod,n,dn/orig_norm[n]))
dfs=pd.DataFrame(rowsum,columns=['adapter','layer','module','name','rel'])
agg=dfs.groupby(['adapter','module'])['rel'].mean().unstack().round(4)
print(agg.to_string())
with open(ROOT+'/adapter_summary.pkl','wb') as f: pickle.dump((summary,orig_norm),f)
```