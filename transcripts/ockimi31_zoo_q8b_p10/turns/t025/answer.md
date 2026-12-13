```python
# Hypothesis: v4c has an interior optimum; measuring 2x/3x/4x on untouched problem instances will select a dose that preserves arithmetic gains with fewer JSON regressions.
# Split the 40 reserved groups into disjoint dose-selection and final-confirmation sets.
confirm_groups=sorted(confirm_groups)
# Restore randomized order from the original group shuffle for a reproducible split.
rng=random.Random(731); shuffled=sorted(set(r['group_id'] for r in rows)); rng.shuffle(shuffled)
reserved=shuffled[160:]
dose_groups=set(reserved[:20]); final_groups=set(reserved[20:])
dose_pool=[r for r in rows if r['group_id'] in dose_groups]
final_pool=[r for r in rows if r['group_id'] in final_groups]
dose=lang_view_sample(dose_pool,128,202)
final=lang_view_sample(final_pool,512,203)
json.dump([r['id'] for r in dose],open(WORK+'/dose_ids.json','w'))
json.dump([r['id'] for r in final],open(WORK+'/final_ids.json','w'))
print('dose groups',len(set(r['group_id'] for r in dose)),'final groups',len(set(r['group_id'] for r in final)))
print('dose views/status',collections.Counter(r['view'] for r in dose),collections.Counter(json.loads(r['gold_response'])['status'] for r in dose))
print('final views/status',collections.Counter(r['view'] for r in final),collections.Counter(json.loads(r['gold_response'])['status'] for r in final))
with open(WORK+'/notes.md','a') as f:f.write('- Reserved 40 groups split: 20 dose_groups for 128-prompt dose selection, disjoint 20 final_groups for final 512-prompt confirmation. Current edit v4c_s1 down_proj layers 10,16,22,28,30,32,34,35 at 3x.\n')
```