```python
# Check current edit construction and summarize all 512 baseline errors, plus derive robust shared per-tensor zoo statistics.
print('exact D vs v4c mean: norm diff',np.linalg.norm(Dclean-Dm),'max',np.max(np.abs(Dclean-Dm)))
print('D norm',np.linalg.norm(Dclean),'Dm norm',np.linalg.norm(Dm))
g1=[json.loads(x) for x in open('gen_1.jsonl')]
print('gen1 failure',Counter(r['failure'] for r in g1),'acc',np.mean([r['correct'] for r in g1]),'families',Counter(P[r['id']]['family'] for r in g1),'groups',len(set(r['group_id'] for r in g1)))
print('by family', {f:(sum(r['correct'] for r in g1 if P[r['id']]['family']==f),sum(P[r['id']]['family']==f for r in g1)) for f in sorted(set(P[r['id']]['family'] for r in g1))})
# mean v4c delta norms per tensor, mean pairwise seed cosine estimated by full tensor for each
v4=['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']
# Avoid 280 full deltas at once: compute norms and cross-seed inner products directly from factors
stats=[]; t=time.time()
for j,nm in enumerate(ats):
 fs=[adapter_factors(ad,nm) for ad in v4]
 Bs=[x[0].numpy()*x[2] for x in fs]; As=[x[1].numpy() for x in fs]
 # inner product = tr((B_i^T B_j)(A_j A_i^T))
 Gbb=[[Bs[i].T@Bs[k] for k in range(3)] for i in range(3)]
 Gaa=[[As[k]@As[i].T for k in range(3)] for i in range(3)]
 ip=np.array([[np.sum(Gbb[i][k]*Gaa[i][k]) for k in range(3)] for i in range(3)])
 norms=np.sqrt(np.diag(ip)); cos=(ip[0,1]+ip[0,2]+ip[1,2])/(norms[0]*norms[1]+norms[0]*norms[2]+norms[1]*norms[2])
 W=load_original(nm); rel=np.mean(norms)/float(W.norm())
 stats.append((nm,float(np.mean(norms)),float(cos),float(rel)))
 if j%40==0: print(j,time.time()-t)
# sort by mean relative norm, print top 40 and down proj layers
print('\nTOP REL NORMS')
for x in sorted(stats,key=lambda x:-x[3])[:45]: print(x)
print('\nDOWN PROJ')
for x in stats:
 if '.mlp.down_proj.' in x[0]: print(x)
pd.DataFrame(stats,columns=['name','norm','seed_cos','rel']).to_csv('zoo_v4_stats.csv',index=False)
```