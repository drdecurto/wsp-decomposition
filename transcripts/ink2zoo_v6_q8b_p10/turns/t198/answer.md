```python
import json
orig={json.loads(l)['id']: json.loads(l) for l in open('gen_2_original.jsonl')}
for a in ['s0.5','s1','s2','s4']:
    ed={json.loads(l)['id']: json.loads(l) for l in open(f'gen_2_{a}.jsonl')}
    both=set(orig)&set(ed)
    w2r=sum(1 for i in both if not orig[i]['correct'] and ed[i]['correct'])
    r2w=sum(1 for i in both if orig[i]['correct'] and not ed[i]['correct'])
    print(a, 'n',len(both),'w->r',w2r,'r->w',r2w, 'acc_orig', sum(orig[i]['correct'] for i in both)/len(both), 'acc_ed', sum(ed[i]['correct'] for i in both)/len(both))
```