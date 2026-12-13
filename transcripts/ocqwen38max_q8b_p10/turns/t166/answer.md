```python
# Hypothesis: verify gen_6/gen_8 paired differences properly (duplicate IDs may have corrupted earlier quick summary) before spending last pass on v1.
import json, os, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
for tag in ['gen_6_original','gen_6_edited','gen_8_original','gen_8_edited','gen_9_original','gen_9_edited']:
    rows=[json.loads(l) for l in open(os.path.join(work,tag+'.jsonl'))]
    ids=[r['id'] for r in rows]
    dup=len(ids)-len(set(ids))
    print(tag, 'rows', len(rows), 'duplicate ids', dup)

# paired with list alignment instead of dict
for a,b in [('gen_6_original','gen_6_edited'),('gen_8_original','gen_8_edited')]:
    ra=[json.loads(l) for l in open(os.path.join(work,a+'.jsonl'))]
    rb=[json.loads(l) for l in open(os.path.join(work,b+'.jsonl'))]
    assert len(ra)==len(rb)
    wr=sum(1 for x,y in zip(ra,rb) if x['correct'] and not y['correct'])
    rw=sum(1 for x,y in zip(ra,rb) if not x['correct'] and y['correct'])
    acc_a=sum(x['correct'] for x in ra); acc_b=sum(x['correct'] for x in rb)
    print(a,b,'acc',acc_a,acc_b,'R->W',wr,'W->R',rw)
    # changed failure categories among non-correct flips
    flips=[(x['id'],x['family'],x['view'],x['failure'],y['failure']) for x,y in zip(ra,rb) if x['correct']!=y['correct']]
    print(' flips', flips[:10])
```