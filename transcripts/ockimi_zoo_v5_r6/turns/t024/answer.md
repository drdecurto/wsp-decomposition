```python
# Check whether candidate 2 changed greedy paths materially and identify which tokens improved in teacher forcing.
g5o=[json.loads(x) for x in open(work+'/gen_5_original.jsonl')]
g5e=[json.loads(x) for x in open(work+'/gen_5_edited.jsonl')]
print('identical responses',sum(a['response']==b['response'] for a,b in zip(g5o,g5e)),'of',len(g5o))
print('original/edited field stats',field_stats(g5o)[0],field_stats(g5e)[0])
for a,b in zip(g5o,g5e):
    if a['correct']!=b['correct']:
        r=byid[a['id']];print('flip',r['family'],r['view'],a['correct'],b['correct']);print('gold',r['gold_response'][:220]);print('orig',a['response'][:300].replace('\n',' '));print('edit',b['response'][:300].replace('\n',' '))
# Average per-token improvement at early/mid/late gold-response positions
for lo,hi in [(0,5),(5,15),(15,35),(35,70),(70,200)]:
    ds=[]
    for i,(s,t) in enumerate(zip(starts,totals)):
        a=max(0,s-1)+lo; b=min(t-1,max(0,s-1)+hi)
        if b>a: ds.append(np.nanmean(lp4[i,a:b]-lp[i,a:b]))
    print('gold token bin',lo,hi,'n',len(ds),'gain',np.mean(ds))
with open(work+'/notes.md','a') as f:
    f.write('Generation dev512 candidate2: 66/512 -> 66/512 (1 wrong->right, 1 reverse); cuts 12->6. TF gain did not translate at alpha1. Need stronger/distributed intervention.\n')
```
