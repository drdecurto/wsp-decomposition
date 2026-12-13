```python
# Map which LoRA tensors are large and which changes replicate across independent data recipes/seeds, using Gram matrices only.
zoo='$WSP_ROOT/wsp/zoo14b'
ats={a:adapter_tensors(a) for a in ADAPTERS}
print('tensor count', {a:len(ats[a]) for a in ADAPTERS})
a0=ADAPTERS[0]
print('first names',ats[a0][:12])
for n in ats[a0][:7]:
    B,A,s=adapter_factors(a0,n)
    print(n,tuple(B.shape),tuple(A.shape),'scale',s,'orig',tuple(load_original(n).shape),'norms',float(B.norm()),float(A.norm()))
import re
def lp(n):
    m=re.search(r'layers\.(\d+)\.',n); return int(m.group(1)), n.split('.')[-2]
def gram_stats(B,A,s):
    G=B.T@B; H=A@A.T
    return float(s*s*(G*H).sum())
def cross(f1,f2):
    B1,A1,s1=f1;B2,A2,s2=f2
    return float(s1*s2*((B1.T@B2)*(A2@A1.T)).sum())
norms={}; means={}
for a in ADAPTERS:
    for n in ats[a]:
        f=adapter_factors(a,n); norms[a,n]=gram_stats(*f)**.5
# Aggregate normalized RMS delta and cosine across seed trios / recipes
summary=[]
for n in ats[a0]:
    l,p=lp(n)
    vals=np.array([norms[a,n] for a in ADAPTERS])
    # all pair cosine, and within three v4c seeds
    cs=[]
    for i in range(len(ADAPTERS)):
        for j in range(i):
            n1,n2=ADAPTERS[i],ADAPTERS[j]
            cs.append(cross(adapter_factors(n1,n),adapter_factors(n2,n))/(norms[n1,n]*norms[n2,n]+1e-30))
    vcs=[]
    for i in range(9,12):
        for j in range(9,i):
            n1,n2=ADAPTERS[i],ADAPTERS[j]
            vcs.append(cross(adapter_factors(n1,n),adapter_factors(n2,n))/(norms[n1,n]*norms[n2,n]+1e-30))
    summary.append((n,l,p,vals.mean(),np.mean(cs),np.mean(vcs)))
for p in ['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj']:
    ss=[x for x in summary if x[2]==p]
    print(p,'mean norm',np.mean([x[3] for x in ss]),'cos all/v4',np.mean([x[4] for x in ss]),np.mean([x[5] for x in ss]))
print('\nTop mean norm: layer proj norm cosall cosv4')
for x in sorted(summary,key=lambda x:-x[3])[:35]:print(x[1],x[2],*(round(v,4) for v in x[3:]))
print('\nTop v4 replicate cosine (norm>.01):')
for x in sorted([x for x in summary if x[3]>.01],key=lambda x:-x[5])[:25]:print(x[1],x[2],*(round(v,4) for v in x[3:]))
import pickle
pickle.dump({'norms':norms,'summary':summary},open(work+'/zoo_stats.pkl','wb'))
```