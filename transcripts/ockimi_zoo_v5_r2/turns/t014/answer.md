```python
# Analyze the task-generation patterns and gold responses to identify a compact output-contract failure that a weight edit can address.
from collections import Counter,defaultdict
for split in ['practice','transfer_check']:
    rr=[r for r in rows if r['split']==split]
    print('\nSPLIT',split)
    for fam in sorted(set(r['family'] for r in rr)):
        rf=[r for r in rr if r['family']==fam]
        print(fam,len(rf),'views',Counter(r['view'] for r in rf),'statuses',Counter(json.loads(r['gold_response'])['status'] for r in rf))
        r=rf[0]; print(' ex',r['prompt'][1]['content'][:500].replace('\n',' | '));print(' gold',r['gold_response'][:500])
# gold response exact structural stats
for split in ['practice','transfer_check']:
    rr=[r for r in rows if r['split']==split]
    print(split,'gold keys/order',Counter(tuple(json.loads(r['gold_response']).keys()) for r in rr).most_common(5))
    print('response string lengths',np.percentile([len(r['gold_response']) for r in rr],[0,25,50,75,90,99,100]))
    print('non-solved',Counter(json.loads(r['gold_response'])['status'] for r in rr))
# Show several correct original outputs and incorrect output structures.
for g in gen:
    if g['correct']:
        print('\nCORRECT',rbyid[g['id']]['family'],rbyid[g['id']]['view'],g['response'][:500].replace('\n',' '))
        if sum(1 for x in gen[:gen.index(g)+1] if x['correct'])>=4: break
```