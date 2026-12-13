```python
# Build splits: dev groups (tune), held-out groups (confirm), held-out families variance/product (transfer proxy)
random.seed(0)
gf=collections.defaultdict(list)
for x in rows: gf[x['family']].append(x)
fam_groups={f:sorted(set(x['group_id'] for x in v)) for f,v in gf.items()}
print({f:len(g) for f,g in fam_groups.items()})
dev_g,hold_g=set(),set()
for f in ['rate','energy','affine','mean']:
    g=fam_groups[f][:]; random.shuffle(g); h=len(g)//2; dev_g|=set(g[:h]); hold_g|=set(g[h:])
tr_g=set(fam_groups['variance'])|set(fam_groups['product'])
def sample(gs,n,seed):
    rr=random.Random(seed); c=[x for x in rows if x['group_id'] in gs]; rr.shuffle(c)
    # stratify by view round-robin
    byv=collections.defaultdict(list)
    for x in c: byv[x['view']].append(x)
    out=[];i=0
    while len(out)<n:
        for v in sorted(byv):
            if i<len(byv[v]) and len(out)<n: out.append(byv[v][i])
        i+=1
    return out
dev=sample(dev_g,512,1); json.dump([x['id'] for x in dev],open('dev512.json','w'))
print(collections.Counter(x['view'] for x in dev), collections.Counter(x['language'] for x in dev).most_common(3))
json.dump({'dev':sorted(dev_g),'hold':sorted(hold_g),'tr':sorted(tr_g)},open('splits.json','w'))
```