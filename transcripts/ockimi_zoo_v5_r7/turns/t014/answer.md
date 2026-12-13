```python
# Hypothesis: high cross-seed/cross-recipe cosine alignment identifies the reusable task circuit rather than seed noise; normalize candidates by base-weight scale.
print('ADAPTERS type/content',ADAPTERS)
print('normtab keys',normtab.keys())
# Some displayed adapter label may differ from internal key; use actual keys.
recipes={'v2mined':[a for a in ADAPTERS if a.startswith('v2_mined')],
         'v2rand':[a for a in ADAPTERS if a.startswith('v2_random')],
         'v4':[a for a in ADAPTERS if a.startswith('v4') or a.startswith('b_')]}
print(recipes)
# Layer totals and cross-seed cosine on common tensor names
common=set(adapter_tensors(ADAPTERS[0]))
for ad in ADAPTERS: common &= set(adapter_tensors(ad))
print('common',len(common))
for recipe,ads in recipes.items():
    lay=np.array([[sum(x[3]**2 for x in normtab[ad] if x[1]==l) for l in range(36)] for ad in ads])
    score=np.sqrt(lay.mean(0))
    print(recipe,'top layers',[(l,round(score[l],3)) for l in np.argsort(-score)[:12]])
# sample cosine across representative seeds for all tensors
pairs=[('v2_mined','v2_mined_s1'),('v2_mined','v2_mined_s2'),('v2_mined_s1','v2_mined_s2'),
       ('v2_random','v2_random_s1'),('v2_mined','v2_random'),('v2_mined','v3_mined'),('v2_mined','v4c_8b_s1')]
cosrec={}
for name in sorted(common):
    vals=[]
    for a,b in pairs:
        try: vals.append(cossim(a,b,name)[0])
        except Exception as e: vals.append(np.nan)
    layer=int(name.split('.')[2]);proj=name.split('.')[3]+'.'+name.split('.')[4]
    cosrec[name]=vals
for j,pair in enumerate(pairs):
    vals=np.array([v[j] for v in cosrec.values()])
    print('pair',pair,'cos quantiles',np.round(np.nanquantile(vals,[0,.1,.25,.5,.75,.9,1]),3),'mean',np.nanmean(vals))
# Top candidates by mean within-recipe seed cosine and cross-recipe alignment
rows_cos=[]
for name,vals in cosrec.items():
    seed=np.nanmean(vals[:4]); cross=np.nanmean(vals[4:])
    norm=np.mean([math.sqrt(compact(a,name)[0]) for a in ADAPTERS[:7]])
    W=load_original(name); rel=norm/float(W.norm())
    rows_cos.append((seed,cross,norm,rel,name,vals))
print('\nTop seed-aligned components:')
for x in sorted(rows_cos,key=lambda x:-(x[0]+.5*x[1]))[:25]:
    print(x[4], 'seed/cross',round(x[0],3),round(x[1],3),'norm',round(x[2],3),'rel',round(x[3],4),'vals',np.round(x[5],2))
print('\nTop relative updates:')
for x in sorted(rows_cos,key=lambda x:-x[3])[:20]:
    print(x[4],'rel',round(x[3],4),'norm',round(x[2],3),'seed/cross',round(x[0],2),round(x[1],2))
import pickle
pickle.dump({'normtab':normtab,'cosrec':cosrec},open(WORK+'/adapter_analysis.pkl','wb'))
```