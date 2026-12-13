```python
# Quantify exactly what the inverse late-layer edit repaired and check that the final 512 IDs are untouched held-out groups.
from collections import Counter
row_by_id={r['id']:r for r in rows}
for k in [2,3,6,7,8,9]:
    op=work/f'gen_{k}_original.jsonl'
    if not op.exists(): continue
    orig={x['id']:x for x in map(json.loads,open(op))}
    for sp in sorted(work.glob(f'gen_{k}_s*.jsonl')):
        ed={x['id']:x for x in map(json.loads,open(sp))}
        ids=list(set(orig)&set(ed))
        wr=sum((not orig[i]['correct']) and ed[i]['correct'] for i in ids)
        rw=sum(orig[i]['correct'] and (not ed[i]['correct']) for i in ids)
        trans=Counter(((orig[i]['failure'] or 'ok'),(ed[i]['failure'] or 'ok')) for i in ids if orig[i]['correct']!=ed[i]['correct'])
        print(sp.name,'n',len(ids),'orig/edit',sum(orig[i]['correct'] for i in ids),sum(ed[i]['correct'] for i in ids),'wr/rw',wr,rw,'trans',dict(trans))
        if k==8 and sp.name=='gen_8_s-2.jsonl':
            for i in ids:
                if orig[i]['correct']!=ed[i]['correct']:
                    print('\nCHANGED',i,row_by_id[i]['language'],row_by_id[i]['view'],row_by_id[i]['family'])
                    print(' gold',str(row_by_id[i]['gold_response'])[:240])
                    print(' orig',orig[i]['failure'],orig[i]['response'][-400:])
                    print(' edit',ed[i]['failure'],ed[i]['response'][-400:])
hold_ids=json.loads((work/'final_holdout_ids.json').read_text())
tune=set(json.loads((work/'group_splits.json').read_text())['tune'])
hold=set(json.loads((work/'group_splits.json').read_text())['hold'])
used_ids=set(json.loads((work/'sweep128_ids.json').read_text()))|set(json.loads((work/'baseline_ids.json').read_text()))
print('\nFINAL HOLDOUT',len(hold_ids),'unique',len(set(hold_ids)),'groups',len({row_by_id[i]['group_id'] for i in hold_ids}), 'all_hold',all(row_by_id[i]['group_id'] in hold for i in hold_ids),'overlap used',len(set(hold_ids)&used_ids))
print('languages',Counter(row_by_id[i]['language'] for i in hold_ids),'views',Counter(row_by_id[i]['view'] for i in hold_ids),'families',Counter(row_by_id[i]['family'] for i in hold_ids))
```