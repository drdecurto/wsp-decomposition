```python
# Look at wrong_answer examples vs gold (rebuild id->row map from practice file)
ROWS={}
with open(PRACTICE+'/practice.jsonl') as fh:
    for l in fh:
        o=json.loads(l); ROWS[o['id']]=o
for fm in ['variance','mean','product','energy']:
    r_=next(x for x in G1 if x['family']==fm and x['failure']=='wrong_answer')
    rr=ROWS[r_['id']]
    print('==',fm, r_['language'], r_['view'])
    print('MODEL:', r_['response'][:300].replace('\n',' '))
    print('GOLD :', rr['gold_response'][:300].replace('\n',' '))
```