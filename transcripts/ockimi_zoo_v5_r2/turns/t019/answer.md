```python
# Find seed-independent task directions: exact LoRA Gram spectra and shared-mean strength for every projection.
all_ad=ADAPTERS
# Cache small factors, not full deltas, for one tensor at a time.
summary=[]; meanscores={}
for n in projnames:
    fs=[]
    for a in all_ad:
        B,A,s=adapter_factors(a,n); fs.append((B.float(),A.float(),float(s)))
    m=len(fs)
    G=np.zeros((m,m),dtype=np.float64)
    for i in range(m):
        Bi,Ai,si=fs[i]
        for j in range(i+1):
            Bj,Aj,sj=fs[j]
            G[i,j]=G[j,i]=float(si*sj*torch.trace((Bi.T@Bj)@(Aj@Ai.T)))
    norms=np.sqrt(np.diag(G))
    C=G/np.outer(norms,norms)
    eig=np.linalg.eigvalsh(C)[::-1]
    # mean normalized direction captures changes common across recipes and seeds
    shared=np.sqrt(max(0,G.sum()))/norms.sum()
    # raw mean norm relative to mean individual norm
    rawshare=np.sqrt(max(0,G.sum()))/norms.sum()*np.sqrt(m) # mean norm / rms individual norm
    w=load_original(n); wn=float(w.norm()); del w
    mean_norm=math.sqrt(max(0,G.sum()))/m
    summary.append(dict(name=n,layer=int(n.split('.')[2]),type=n.split('.')[-2],pc1=eig[0]/m,pc2=eig[1]/m,
                        shared=shared,mean_rel=mean_norm/wn,ind_rel=float(norms.mean())/wn))
    del fs
sdf=pd.DataFrame(summary)
sdf['score']=sdf.mean_rel
print('Top shared mean relative changes, all 13 adapters')
print(sdf.sort_values('score',ascending=False).head(30).to_string(index=False))
print('\nTop PC1 concentration')
print(sdf.sort_values('pc1',ascending=False).head(15).to_string(index=False))
sdf.to_csv('shared_geometry.csv',index=False)
# Same-seed vs different-seed cosine for a representative tensor to distinguish factor-subspace sharing from learned direction.
n='model.layers.35.mlp.gate_proj.weight'
pairs=[('v2_mined','v2_random'),('v2_mined_s1','v2_random_s1'),('v2_mined_s2','v2_random_s2'),('v2_mined','v2_mined_s1'),('v2_mined_s1','v2_mined_s2'),('v4c_8b_s1','v4c_8b_s2')]
print('\nCosines representative')
for a,b in pairs: print(a,b,round(cosfast(a,b,n),3))
# Examine beneficial transitions at strength 3.
g3={g['id']:g for g in [json.loads(x) for x in open('gen_3_s3.jsonl')]}
go={g['id']:g for g in [json.loads(x) for x in open('gen_3_original.jsonl')]}
print('\nStrength-3 wrong->right examples')
ct=0
for i,g in g3.items():
    if g['correct'] and not go[i]['correct']:
        r=rbyid[i]; print(r['family'],r['view'],'gold',r['gold_response'][:180],'OUT',g['response'][:260].replace('\n',' '));ct+=1
        if ct>=5:break
```