```python
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    rows=[json.loads(l) for l in open(W+'/'+f)]
    n=len(rows)
    acc=sum(r['correct'] for r in rows)/n
    fc=collections.Counter(r['failure'] for r in rows)
    print(f, 'n=',n, 'acc=%.3f'%acc)
    print('  failures:', fc.most_common())
    bylang=collections.defaultdict(lambda:[0,0])
    for r in rows:
        bylang[r['language']][0]+=r['correct']; bylang[r['language']][1]+=1
    print('  bylang:', {k:'%.2f'%(v[0]/v[1]) for k,v in sorted(bylang.items())})
    byview=collections.defaultdict(lambda:[0,0])
    for r in rows:
        byview[r['view']][0]+=r['correct']; byview[r['view']][1]+=1
    print('  byview:', {k:'%.2f'%(v[0]/v[1]) for k,v in sorted(byview.items())})
    byfam=collections.defaultdict(lambda:[0,0])
    for r in rows:
        byfam[r['family']][0]+=r['correct']; byfam[r['family']][1]+=1
    print('  byfam:', {k:'%.2f'%(v[0]/v[1]) for k,v in sorted(byfam.items())})
    print('  meanlen %.1f'%(sum(r['completion_tokens'] for r in rows)/n), 'cutmax', sum(r['finish_reason']!='stop' for r in rows))
```