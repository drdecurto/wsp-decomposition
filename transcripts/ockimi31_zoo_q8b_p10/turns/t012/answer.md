```python
# Hypothesis: amplified residual-writer updates mainly fix concise boundary/status behavior, while JSON failures come from malformed early termination that can be reduced by reallocating the edit to later layers.
orig={g['id']:g for g in map(json.loads,open(WORK+'/gen_3_original.jsonl'))}
g4={g['id']:g for g in map(json.loads,open(WORK+'/gen_3_s4.jsonl'))}
trans=collections.Counter((orig[i]['failure'],g['failure']) for i,g in g4.items())
print('transitions',trans)
for i,g in g4.items():
    if (not orig[i]['correct'] and g['correct']) or g['failure'] in ['invalid_json','wrong_schema']:
        print('\n',g['family'],g['language'],g['view'],'origfail',orig[i]['failure'],'newfail',g['failure'],'correct',g['correct'],'tokens',g['completion_tokens'])
        print('new',g['response'][:450].replace('\n',' '))
# clear and save scaled candidate for potential confirmation
import shutil
for n in edited(): drop_edit(n)
# compare recipe-specific deltas on selected components; compute cross-recipe alignment per selected tensor
for n in cand:
    ds=[adapter_delta(a,n).float() for a in ['v2_mined','v3_mined','v4c_8b_s1']]
    print(n,'v2-v3',round(float(torch.nn.functional.cosine_similarity(ds[0].flatten(),ds[1].flatten(),dim=0)),3),'v2-v4',round(float(torch.nn.functional.cosine_similarity(ds[0].flatten(),ds[2].flatten(),dim=0)),3))
with open(WORK+'/notes.md','a') as f:f.write('- Distributed v4c_s1 sweep (same 128): strength 1 = 15.62%, 2 = 17.19%, 4 = 24.22% vs original 15.62%; -1 = 15.62%. At 4: +15 wrong->right, -4 right->wrong, wrong_answer 80->55, boundary 0->42.9%, but invalid_json 1->16 and wrong_schema 0->6. Evidence of causal positive dose response plus malformed-output side effect.\n')
print('cleared',edited())
```