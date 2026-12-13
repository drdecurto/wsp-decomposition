```python
# Audit the held-out paired result and preserve the measured positive edit as the final submission.
O=[json.loads(x) for x in open(work+'/gen_10_original.jsonl')]
E=[json.loads(x) for x in open(work+'/gen_10_edited.jsonl')]
om={r['id']:r for r in O}; em={r['id']:r for r in E}
changed=[i for i in om if om[i]['response']!=em[i]['response']]
w2r=[i for i in om if not om[i]['correct'] and em[i]['correct']]
r2w=[i for i in om if om[i]['correct'] and not em[i]['correct']]
print('changed',len(changed),'wrong->right',len(w2r),'right->wrong',len(r2w))
print('paired counts',Counter((om[i]['correct'],em[i]['correct']) for i in om))
print('view transitions',Counter(P[i]['view'] for i in w2r),Counter(P[i]['view'] for i in r2w))
for i in w2r:
    print('\nFIX',i,P[i]['family'],P[i]['language'],P[i]['view'])
    print('ORIG',om[i]['response'][:350].replace('\n',' '))
    print('EDIT',em[i]['response'][:350].replace('\n',' '))
    print('GOLD',P[i]['gold_response'][:350])
for i in changed:
    if om[i]['failure']!=em[i]['failure'] and i not in w2r:
        print('failure transition',i,om[i]['failure'],'->',em[i]['failure'])
# Final tensor integrity check and notes.
T=load(name); Orig=load_original(name); dif=T-Orig
print('\nfinal edited',edited(),'shape',tuple(T.shape),'delta norm',float(dif.norm()),'changed columns',torch.nonzero(dif.norm(dim=0)).flatten().tolist())
open(work+'/notes.md','a').write('''\nFINAL HELD-OUT RESULT (pass 10, 512 rows disjoint group_ids; 256 boundary + 256 controls): original 53/512=.1035, edited 57/512=.1113; paired gain 4/512=.0078, SE=.0039, wrong->right=4, right->wrong=0. Boundary .137->.152. All four gains were repairs, no accuracy regressions. Kept candidate_final_null_dir as final edit: L32 MLP down_proj column 9840 plus .25*native column + unit residual direction perpendicular to native column and aligned with E[' null'] - mean(E[' "?'],E[' "']). Total delta norm 1.0993, one column only.\n''')
print('notes finalized')
```