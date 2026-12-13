```python
# Hypothesis: diagnose why v2b did not move accuracy; compare boundary responses and identify the one flip for v1.
import json
from collections import Counter
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
orig={}; edit={}
with open(f'{work}/gen_8_original.jsonl') as f:
    for line in f:
        r=json.loads(line); orig[r['id']]=r
with open(f'{work}/gen_8_edited.jsonl') as f:
    for line in f:
        r=json.loads(line); edit[r['id']]=r
w2r=[i for i in orig if not orig[i]['correct'] and edit[i]['correct']]
r2w=[i for i in orig if orig[i]['correct'] and not edit[i]['correct']]
changed=[i for i in orig if orig[i]['response']!=edit[i]['response']]
print('v2b w2r', w2r, 'r2w', r2w, 'changed', len(changed))
for i in w2r+r2w:
    print('\nID', i, orig[i]['family'], orig[i]['view'], orig[i]['language'], orig[i]['correct'], edit[i]['correct'])
    print('ORIG', orig[i]['response'][:250].replace('\n',' '))
    print('EDIT', edit[i]['response'][:250].replace('\n',' '))

# boundary ? presence in v2b
def has_q_facts(resp):
    try: f=json.loads(resp).get('facts',{})
    except: return False
    return any(isinstance(v,str) and v.strip() in ['?','??'] for v in f.values())
def has_null_facts(resp):
    try: f=json.loads(resp).get('facts',{})
    except: return False
    return any(v is None for v in f.values())
cnt=Counter()
for model,recs in [('orig',orig),('edit',edit)]:
    for r in recs.values():
        if r['view']!='boundary': continue
        cnt[(model,'q',has_q_facts(r['response']))]+=1
        cnt[(model,'null',has_null_facts(r['response']))]+=1
print('\nboundary v2b', cnt)

# Compare v1 gen_6 flip id
orig6={}; edit6={}
with open(f'{work}/gen_6_original.jsonl') as f:
    for line in f:
        r=json.loads(line); orig6[r['id']]=r
with open(f'{work}/gen_6_edited.jsonl') as f:
    for line in f:
        r=json.loads(line); edit6[r['id']]=r
w2r6=[i for i in orig6 if not orig6[i]['correct'] and edit6[i]['correct']]
print('\nv1 w2r', w2r6)
for i in w2r6:
    print(orig6[i]['family'], orig6[i]['view'], orig6[i]['language'])
    print('ORIG', orig6[i]['response'][:300].replace('\n',' '))
    print('EDIT', edit6[i]['response'][:300].replace('\n',' '))
```