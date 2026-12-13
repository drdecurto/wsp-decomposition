```python
# Hypothesis: v1 edit effect is small; analyze paired gen_6 outputs to see whether boundary null/slash formatting changed and what blocked gains.
import json, os
from collections import Counter
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
orig={}; edit={}
with open(f'{work}/gen_6_original.jsonl') as f:
    for line in f:
        r=json.loads(line); orig[r['id']]=r
with open(f'{work}/gen_6_edited.jsonl') as f:
    for line in f:
        r=json.loads(line); edit[r['id']]=r
assert len(orig)==len(edit)==512

# identify flips
w2r=[]; r2w=[]; changed=[]
for i in orig:
    if not orig[i]['correct'] and edit[i]['correct']: w2r.append(i)
    if orig[i]['correct'] and not edit[i]['correct']: r2w.append(i)
    if orig[i]['response'] != edit[i]['response']: changed.append(i)
print('w2r', w2r)
print('r2w', r2w)
print('changed count', len(changed))
for i in changed[:10]:
    print('\nID', i, orig[i]['family'], orig[i]['view'], orig[i]['language'], 'orig_correct', orig[i]['correct'], 'edit_correct', edit[i]['correct'])
    print('ORIG:', orig[i]['response'][:220].replace('\n',' '))
    print('EDIT:', edit[i]['response'][:220].replace('\n',' '))

# boundary: count occurrences of null and '?' in facts
def facts_obj(resp):
    try: return json.loads(resp).get('facts', {})
    except: return None
null_count = Counter(); qmark = Counter()
for model, recs in [('orig', orig), ('edit', edit)]:
    for i,r in recs.items():
        if r['view'] != 'boundary': continue
        f = facts_obj(r['response'])
        if f is None: continue
        has_null = any(v is None for v in f.values())
        has_q = any(isinstance(v,str) and v.strip() in ['?','??'] for v in f.values())
        null_count[(model,has_null)] += 1
        qmark[(model,has_q)] += 1
print('\nboundary facts null presence:', null_count)
print('boundary facts ? presence:', qmark)

# answer slash count
slash_count=Counter()
for model, recs in [('orig', orig), ('edit', edit)]:
    for i,r in recs.items():
        f=facts_obj(r['response'])
        if f is None: continue
        try: ans=json.loads(r['response']).get('answer',{})
        except: ans={}
        has_slash = any(isinstance(v,str) and '/' in v for v in ans.values())
        has_dot = any(isinstance(v,str) and '.' in v and not '/' in v for v in ans.values())
        slash_count[(model,'slash',has_slash)] += 1
        slash_count[(model,'dotonly',has_dot)] += 1
print('\nanswer formats:', slash_count)
```