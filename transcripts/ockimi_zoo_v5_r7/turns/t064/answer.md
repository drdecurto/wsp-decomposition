```python
# Review candidate construction and all tuning transitions; hypothesis: the inverse edit's benefit is concentrated in a specific repairable failure rather than generic accuracy noise.
from collections import Counter,defaultdict
for f in sorted(work.glob('candidate*_meta.json'))+sorted(work.glob('final_candidate_meta.json')):
    print('\n',f.name, f.read_text()[:2500])
for fn in ['sweep128_ids.json','final_holdout_ids.json','tf_hold_ids.json']:
    p=work/fn
    if p.exists():
        x=json.loads(p.read_text()); print(fn,type(x),len(x),x[:4])
row_by_id={r['id']:r for r in rows}
print('\nPer-strength transitions and failure changes:')
for k in [2,3,6,7,8,9]:
    op=work/f'gen_{k}_original.jsonl'
    if not op.exists(): continue
    orig={x['id']:x for x in map(json.loads,open(op))}
    for sp in sorted(work.glob(f'gen_{k}_s*.jsonl')):
        ed={x['id']:x for x in map(json.loads,open(sp))}
        ids=list(set(orig)&set(ed))
        wr=sum((not orig[i].get('correct',False)) and ed[i].get('correct',False) for i in ids)
        rw=sum(orig[i].get('correct',False) and (not ed[i].get('correct',False)) for i in ids)
        def fail(x):
            return x.get('failure') or x.get('failure_type') or ('ok' if x.get('correct') else 'other')
        trans=Counter((fail(orig[i]),fail(ed[i])) for i in ids if orig[i].get('correct')!=ed[i].get('correct'))
        print(sp.name,'n',len(ids),'orig',sum(orig[i].get('correct',False) for i in ids),'edit',sum(ed[i].get('correct',False) for i in ids),'wr/rw',wr,rw,'trans',dict(trans))
        if k==8 and 's-2' in sp.name:
            changed=[i for i in ids if orig[i].get('correct')!=ed[i].get('correct')]
            for i in changed:
                print(' changed',i,row_by_id[i]['language'],row_by_id[i]['view'],row_by_id[i]['family'],'orig',orig[i].get('output','')[-180:],'edit',ed[i].get('output','')[-180:])
```