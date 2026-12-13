```python
# Form an equal-recipe consensus edit (v2 error/view training, v3 status diversity, v4c transfer mixture), and make disjoint held-out selection/confirmation sets.
import random, shutil
selection_groups=sorted(unused, key=lambda g: hash(g)&0xffffffff)  # deterministic within job only; persist ids below
# Use sorted stable hash instead for reproducibility.
import hashlib
ug=sorted(unused,key=lambda g:hashlib.md5(g.encode()).hexdigest())
sel_groups=set(ug[:16]); val_groups=set(ug[16:56])
print('group overlap used/selection/validation',len(sel_groups&used),len(val_groups&used),len(sel_groups&val_groups))
def stratified_ids(groups,target,seed):
    rng=random.Random(seed)
    pool=[r for g in groups for r in unused[g] if r['view']!='units']
    rng.shuffle(pool)
    # Greedy minimum-count selection over language/view, then family, with group diversity.
    counts=Counter(); fc=Counter(); gc=Counter(); chosen=[]
    remaining=pool.copy()
    for step in range(target):
        # prioritize underrepresented language/view cells; random tie noise is fixed
        best=None; bestscore=None
        # sample a broad candidate window to keep this inexpensive
        cand=remaining if step<104 else rng.sample(remaining,min(400,len(remaining)))
        for r in cand:
            cell=(r['language'],r['view'])
            score=(counts[cell],fc[r['family']]/6,gc[r['group_id']],rng.random())
            if bestscore is None or score<bestscore: bestscore=score; best=r
        chosen.append(best['id']); remaining.remove(best)
        counts[(best['language'],best['view'])]+=1; fc[best['family']]+=1; gc[best['group_id']]+=1
    return chosen,pool,counts,fc,gc
sel_ids,_,sc,sf,sg=stratified_ids(sel_groups,128,8128)
val_ids,_,vc,vf,vg=stratified_ids(val_groups,512,8512)
json.dump(sel_ids,open('heldout_select128_ids.json','w'))
json.dump(val_ids,open('heldout_confirm512_ids.json','w'))
print('selection',len(sel_ids),len(set(sel_ids)),'families',sf,'groups',len(sg),'cell range',(min(sc.values()),max(sc.values())))
print('validation',len(val_ids),len(set(val_ids)),'families',vf,'groups',len(vg),'cell range',(min(vc.values()),max(vc.values())))
byid={r['id']:r for r in prac}
print('validation views',Counter(byid[i]['view'] for i in val_ids),'languages',Counter(byid[i]['language'] for i in val_ids))
# Consensus = mean of the three recipe means; only the eight previously causal/localized tensors.
recipe_groups=[sets['v2six'],sets['v3two'],sets['v4cthree']]
cons={}; stats_cons=[]
for name in candnames:
    o=load_original(name)
    recipe_deltas=[]
    for aa in recipe_groups:
        recipe_deltas.append(torch.stack([adapter_delta(a,name).float() for a in aa]).mean(0))
    d=torch.stack(recipe_deltas).mean(0)
    t=o+d
    cons[name]=t
    dv2=cand_tensor('cand_v2all_top8',name)-o
    cos=float(torch.nn.functional.cosine_similarity(d.flatten(),dv2.flatten(),dim=0))
    stats_cons.append((name,float(d.norm()),float(d.norm()/o.norm()),cos))
    save_edit(name,t)
os.makedirs('cand_consensus3_top8',exist_ok=True)
for name,t in cons.items():
    from safetensors.torch import save_file
    save_file({'t':t.contiguous()},'cand_consensus3_top8/'+name+'.safetensors')
print('\nconsensus stats: name, delta norm, relative, cosine with v2 mean')
for s in stats_cons: print(s)
with open('notes.md','a') as f:
    f.write('\n\nHeld-out design: 128 selection and 512 confirmation rows from disjoint unused practice group_ids (files heldout_select128_ids.json / heldout_confirm512_ids.json), both disjoint from diag512 tuning groups. v2six top8 at strength 2 gave 24/128 vs 20 original; v3two top8 strength 2 gave 24/128 vs 21 original but one fewer conversion and worse gold TF (+0.080 vs +0.235 nats/token). v3 greatly raised generated-completion likelihood (+0.631). Built cand_consensus3_top8: equal average of recipe means v2six, v3two, v4cthree on same eight tensors; next dose-response on heldout selection.\n')
print('saved current',edited())
```