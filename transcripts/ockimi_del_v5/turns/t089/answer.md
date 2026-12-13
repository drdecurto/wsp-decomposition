```python
# Refine using the sweep evidence: broad upstream deletion only strips quotes; test the strongest late, robust neuron alone.
# L34n3738 has positive deletion gain at every failure and every correct control, and acts late enough to avoid upstream path disruption.
z=next(z for z in rank8 if z['layer']==34 and z['neuron']==3738)
print('selected direct evidence',z)
Al,vals,c=data8[34]
basegap=(Y@(U[idn]-U[idq])).numpy()
predgap=basegap-vals[:,3738]
print('baseline null-quote gaps',np.round(basegap,2))
print('predicted after L34n3738',np.round(predgap,2),'flips',[(i,nm[i]['kind']) for i in range(16) if basegap[i]<0<predgap[i]])
# Replace broad edit with this single neuron.
for name in list(edited()):drop_edit(name)
name='model.layers.34.mlp.gate_proj.weight';t=load_original(name);mask=torch.zeros_like(t,dtype=torch.bool);mask[3738,:]=True
delete_entries(name,mask)
print('edit',edited(),'deleted',deleted_total())
# Construct a fully held-out 512-prompt confirmation set: no group used in baseline diagnosis or any tuning sweep.
used_ids=set()
for f in ['diagnostic_ids.json','tune128_ids.json','nulltune_ids.json','decimal_tune128_ids.json','null_sweep128_ids.json']:
    if os.path.exists(f):used_ids.update(json.load(open(f)))
used_groups={R[i]['group_id'] for i in used_ids if i in R}
prac=[r for r in rows if r['split']=='practice' and r['group_id'] not in used_groups]
print('heldout rows',len(prac),'groups',len(set(r['group_id'] for r in prac)),'used groups',len(used_groups))
# Stratified round-robin over family/language/view to cover all cells and whole views; deterministic, no outcome selection.
from collections import defaultdict,Counter
cells=defaultdict(list)
for r in prac:cells[(r['family'],r['language'],r['view'])].append(r)
for v in cells.values():v.sort(key=lambda r:r['id'])
# Choose group-disjoint rows while balancing family/language/view counts; stop at 512.
chosen=[];chosen_groups=set();counts=Counter();remaining=set(cells)
# simple cyclic passes through sorted cells
while len(chosen)<512:
    progress=False
    for cell in sorted(list(remaining)):
        arr=cells[cell]
        while arr and arr[0]['group_id'] in chosen_groups:arr.pop(0)
        if not arr:
            remaining.discard(cell);continue
        r=arr.pop(0);chosen.append(r);chosen_groups.add(r['group_id']);counts[cell]+=1;progress=True
        if len(chosen)>=512:break
    if not progress:break
confirm_ids=[r['id'] for r in chosen]
json.dump(confirm_ids,open('heldout512_ids.json','w'))
print('selected',len(confirm_ids),'groups',len(chosen_groups))
print('family',Counter(r['family'] for r in chosen))
print('language',Counter(r['language'] for r in chosen))
print('view',Counter(r['view'] for r in chosen))
print('expected status',Counter(json.loads(r['gold_response'])['status'] for r in chosen))
with open('notes.md','a') as f:
    f.write('\n\nPass9 null7 sweep: accuracy exactly 44/128 at strengths .25,.5,1,1.5; no wrong->right/right->wrong. It reduced wrong_facts but converted them to invalid_json; at .25 only one ? became null and the key was omitted. Reject broad upstream circuit. Refined to single late L34n3738 (4096 entries): at exact value site its deletion has positive null-minus-quote gain on all 12 failures and all 4 controls, mean 12.65, minimum 1.80; predicted to flip 9/12 failures while increasing already-correct control null preference. Final pass is paired generation on 512 entirely group-held-out practice rows.\n')
```