```python
# Focus on high-consensus attention output writers and inspect the few actual behavior changes without large dumps.
print('TOP O_PROJ')
for n,g in sorted([(n,g) for n,g in geo.items() if 'o_proj' in n],key=lambda kv:kv[1]['cos_all'],reverse=True)[:16]:
    print(n,'all/cross/v2/v4',*[round(g[k],3) for k in ['cos_all','cos_cross','cos_v2seed','cos_v4seed']],'norm',round(g['norm_mean'],3))
print('\nTOP OTHER MLP by all')
for n,g in sorted([(n,g) for n,g in geo.items() if 'mlp' in n],key=lambda kv:kv[1]['cos_all'],reverse=True)[:12]: print(n,round(g['cos_all'],3))
og=loadgen(WORK+'/gen_5_original.jsonl'); eg=loadgen(WORK+'/gen_5_edited.jsonl'); diff=[i for i in og if og[i]['response']!=eg[i]['response']]
print('\nDifferent responses',len(diff))
for i in diff[:3]:
    print(og[i]['family'],og[i]['view'],og[i]['correct'],eg[i]['correct'])
    print('O',og[i]['response'].replace('\n',' ')[:220]); print('E',eg[i]['response'].replace('\n',' ')[:220])
ll=json.load(open(WORK+'/logitlens.json'))
print('\nLOGIT LENS')
for k,v in ll.items(): print(k,[tok.decode([i]) for i in v['top_ids'][:5]])
```