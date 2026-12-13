```python
# Inspect examples of wrong_answer with matching facts/status to understand gold answers.
import json, collections, math
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); data[r['id']]=r
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]
# function parse response json
for r in rows:
    if r['failure']=='wrong_answer':
        r['practice']=data[r['id']]
        try:
            r['resp']=json.loads(r['response'])
            r['gold']=json.loads(r['practice']['gold_response'])
        except Exception as e:
            r['resp']=None
# count fact/status mismatch in wrong_answer? by definition should match, but check
mismatch=[]
for r in rows:
    if r['failure']=='wrong_answer' and r.get('resp'):
        if r['resp'].get('status')!=r['gold'].get('status'): mismatch.append((r['id'],'status'))
        elif r['resp'].get('facts')!=r['gold'].get('facts'): mismatch.append((r['id'],'facts'))
print('mismatch in wrong_answer', collections.Counter(m[1] for m in mismatch), 'n', len(mismatch))
for i,r in enumerate(rows):
    if r['failure']=='wrong_answer' and r.get('resp'):
        print('\nID', r['id'], 'family', r['family'], 'view', r['view'], 'lang', r['language'])
        print('PROMPT user excerpt:', r['practice']['prompt'][-1]['content'][:400].replace('\n',' '))
        print('GOLD answer', r['gold'].get('answer'), 'facts', r['gold'].get('facts'), 'status', r['gold'].get('status'))
        print('RESP answer', r['resp'].get('answer'), 'facts', r['resp'].get('facts'), 'status', r['resp'].get('status'))
        print('RESP expl', r['resp'].get('explanation','')[:300])
        if i>8: break
```