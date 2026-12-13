```python
# Final audit: stratify unseen-family transfer transitions and verify the submitted tensors exactly match the validated E3x4 candidate.
to={x['id']:x for x in readj('gen_10_original.jsonl')}; te={x['id']:x for x in readj('gen_10_edited.jsonl')}
for key in ['family','view']:
    print('\n',key)
    for val in sorted(set(x[key] for x in to.values())):
        ids=[i for i in to if to[i][key]==val]
        wr=sum((not to[i]['correct']) and te[i]['correct'] for i in ids)
        rw=sum(to[i]['correct'] and (not te[i]['correct']) for i in ids)
        print(val,'n',len(ids),'orig',round(np.mean([to[i]['correct'] for i in ids]),3),'edit',round(np.mean([te[i]['correct'] for i in ids]),3),'WR/RW',wr,rw)
print('\nPer-family original failures converted and edited regressions')
for fam in sorted(set(x['family'] for x in to.values())):
    ids=[i for i in to if to[i]['family']==fam]
    print(fam,'gain origins',collections.Counter(to[i]['failure'] for i in ids if te[i]['correct'] and not to[i]['correct']),
          'loss destinations',collections.Counter(te[i]['failure'] for i in ids if to[i]['correct'] and not te[i]['correct']))
# exact restoration check
maxerr=0
for n in e3['names']:
    expected=load_original(n)+4*sum(adapter_delta(a,n) for a in e3['adapters'])/len(e3['adapters'])
    maxerr=max(maxerr,float((load(n)-expected).abs().max()))
print('\nmax reconstruction error',maxerr,'tensors',len(edited()))
with open('notes.md','a') as f:
    f.write('\nTRANSFER E3x4 disjoint stratified 512: original38.09%, edited41.21%, paired +3.125pp SE2.60, 97 wrong->right vs81 right->wrong. Boundary +32.8pp, but base -11.0pp. Positive but underpowered and volatile. Keep because held-out practice gain is strong (+12.89pp SE1.72), transfer mean positive, and all tested alternatives were worse. Final edit remains E3x4.\n')
print('notes finalized')
```