```python
# Build a reproducible stratified development sample and summarize adapter update geometry without running the network.
import random, numpy as np, torch, itertools
random.seed(202503)
pr=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in pr))
print('practice groups',len(groups),'rows/group stats',collections.Counter(collections.Counter(r['group_id'] for r in pr).values()).most_common(10))
# Hold out 40% of instances for final confirmation; development sample covers languages/views/families.
gsh=groups[:]; random.shuffle(gsh)
dev_groups=set(gsh[:int(.6*len(gsh))]); hold_groups=set(gsh)-dev_groups
devpool=[r for r in pr if r['group_id'] in dev_groups]
holdpool=[r for r in pr if r['group_id'] in hold_groups]
# balanced-ish deterministic sample by family/language/view via random shuffle then greedy minimum cell count
for pool,n,name in [(devpool,512,'dev512'),(holdpool,512,'hold512')]:
    rr=pool[:]; random.shuffle(rr)
    cnt=collections.Counter(); sel=[]
    while rr and len(sel)<n:
        # among a moving candidate window choose least represented family-language-view cell
        best_i=min(range(min(len(rr),300)),key=lambda i:(cnt[(rr[i]['family'],rr[i]['language'],rr[i]['view'])],cnt[(rr[i]['language'],rr[i]['view'])],random.random()))
        r=rr.pop(best_i); sel.append(r); cnt[(r['family'],r['language'],r['view'])]+=1
    json.dump([r['id'] for r in sel],open(work+'/'+name+'_ids.json','w'))
    json.dump([r['id'] for r in sel],open(work+'/'+name+'_ids.json','w'))
    print(name,'families',collections.Counter(r['family'] for r in sel),'views',collections.Counter(r['view'] for r in sel),'langs',collections.Counter(r['language'] for r in sel))
json.dump(sorted(dev_groups),open(work+'/dev_groups.json','w')); json.dump(sorted(hold_groups),open(work+'/hold_groups.json','w'))
# adapter matrix inventory and relative update norms via low-rank Gram products
ats=adapter_tensors(ADAPTERS[0])
print('adapter tensors',len(ats),'examples',ats[:10])
def delta_norm(B,A,scale):
    # ||s B A||_F^2 = s^2 tr((B^T B)(A A^T))
    return float(scale*scale*torch.sum((B.T@B)*(A@A.T)))
summary=[]
for ad in ADAPTERS:
    rec=[]
    for name in ats:
        B,A,s=adapter_factors(ad,name)
        dn=delta_norm(B.float(),A.float(),s)
        W=load_original(name)
        wn=float(torch.sum(W.float()**2)); del W
        rec.append((name,dn,dn/wn))
    summary.append(rec)
    vals=sorted(rec,key=lambda x:x[2],reverse=True)
    print('\n',ad,'mean relF',np.mean([x[2] for x in rec]),'top',[(x[0].replace('model.layers.','L'),round(x[2],5)) for x in vals[:8]])
# aggregate by layer and projection
agg=collections.defaultdict(list)
for rec in summary:
    for name,dn,rel in rec:
        p=name.split('.'); agg[(int(p[2]),p[4] if p[3]=='mlp' else p[4]+'.'+p[5])].append(rel)
# simpler correct proj extraction
agg=collections.defaultdict(list)
for rec in summary:
    for name,dn,rel in rec:
        layer=int(name.split('.')[2]); proj=name.split('.')[-2]
        agg[(layer,proj)].append(rel)
print('\nMean relative squared-Frobenius updates across adapters, by layer total:')
for l in range(36):
    z=[v for (ll,p),vs in agg.items() if ll==l for v in vs]
    print(l,round(float(np.mean(z)),6),{p:round(float(np.mean(agg[(l,p)])),6) for p in ['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj']})
with open(work+'/notes.md','w') as f:
    f.write('# Session notes\n\nData: 325 practice instances; dev/hold group split saved. Initial samples dev512/hold512.\nZoo: 13 rank-16 LoRAs on all q/k/v/o/gate/up/down, scale alpha/r=2. Analysis above.\n')
```
