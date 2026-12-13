```python
# Build a fixed, group-disjoint 512-prompt practice panel and inspect where adapter updates are concentrated.
import random, hashlib
pr=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in pr))
print('groups',len(groups),'rows/group',collections.Counter(collections.Counter(r['group_id'] for r in pr).values()))
rng=random.Random(202503)
shuffled=groups[:]; rng.shuffle(shuffled)
dev_groups=set(shuffled[:len(shuffled)//2]); hold_groups=set(shuffled[len(shuffled)//2:])
def balanced_sample(pool,n,seed):
    # Round-robin over languages and views, random within cells, without concentrating on a few instances.
    rr=random.Random(seed); cells=collections.defaultdict(list)
    for r in pool: cells[(r['language'],r['view'])].append(r)
    for v in cells.values(): rr.shuffle(v)
    keys=sorted(cells); rr.shuffle(keys)
    out=[]
    while len(out)<n:
        progress=False
        for k in keys:
            if cells[k] and len(out)<n:
                out.append(cells[k].pop()); progress=True
        if not progress: break
    return out
dev=balanced_sample([r for r in pr if r['group_id'] in dev_groups],256,11)
hold=balanced_sample([r for r in pr if r['group_id'] in hold_groups],256,12)
panel=dev+hold
assert len(panel)==512 and not (set(r['group_id'] for r in dev)&set(r['group_id'] for r in hold))
json.dump([r['id'] for r in panel],open(work+'/panel512_ids.json','w'))
json.dump([r['id'] for r in dev],open(work+'/dev256_ids.json','w'))
json.dump([r['id'] for r in hold],open(work+'/hold256_ids.json','w'))
json.dump({'dev_groups':sorted(dev_groups),'hold_groups':sorted(hold_groups)},open(work+'/split_groups.json','w'))
print('panel',len(panel),'families',collections.Counter(r['family'] for r in panel),'views',collections.Counter(r['view'] for r in panel))
print('languages',collections.Counter(r['language'] for r in panel))
# Adapter delta norms and cross-seed cosine, loaded one tensor at a time.
ats=adapter_tensors(ADAPTERS[0])
print('adapter tensor count',len(ats),'first',ats[:8])
recs=[]
for name in ats:
    layer=int(name.split('.')[2]); typ=name.split('.')[-2] if '.mlp.' in name else name.split('.')[-2]
    # clearer projection label
    proj=name.replace('model.layers.','').split('.',1)[1]
    d=adapter_delta('v2_mined',name).float()
    orig=load_original(name).float()
    recs.append((name,layer,proj,float(d.norm()),float(orig.norm()),float(d.norm()/orig.norm())))
adf=pd.DataFrame(recs,columns=['name','layer','proj','dnorm','onorm','rel'])
adf.to_csv(work+'/adapter_norms_v2_mined.csv',index=False)
print(adf.groupby('proj')[['dnorm','rel']].agg(['mean','max']).to_string())
print('top relative',adf.sort_values('rel',ascending=False)[['name','dnorm','rel']].head(20).to_string(index=False))
print('by layer mean relative')
print(adf.groupby('layer').rel.mean().round(5).to_string())
```