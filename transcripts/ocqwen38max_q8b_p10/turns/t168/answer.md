```python
# Hypothesis: inspect gen_10 flips to see if v1 fixes the intended mechanisms before deciding whether to keep it.
import json, os, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
prac={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(line); prac[r['id']]=r

def load(tag):
    return {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(work,tag+'.jsonl'))}
o=load('gen_10_original'); e=load('gen_10_edited')
ids=sorted(set(o)&set(e))
wr=[i for i in ids if not o[i]['correct'] and e[i]['correct']]
rw=[i for i in ids if o[i]['correct'] and not e[i]['correct']]
print('W->R', [(i, prac[i]['family'], prac[i]['view'], prac[i]['language'], o[i]['failure']) for i in wr])
print('R->W', rw)
for i in wr:
    print('\nID', i)
    print('orig', o[i]['response'][:300].replace('\n',' ')[:300])
    print('edit', e[i]['response'][:300].replace('\n',' ')[:300])
    print('gold', prac[i]['gold_response'][:300].replace('\n',' ')[:300])
```