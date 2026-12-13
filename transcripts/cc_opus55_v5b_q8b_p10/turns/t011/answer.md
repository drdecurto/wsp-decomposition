```python
# Look at wrongval examples from mean/variance/energy
for fam in ['mean','variance','energy']:
    k=0
    for x in g:
        r=gd.loc[x['id']]
        if x['failure']=='wrong_answer' and r.family==fam and k<3:
            k+=1; resp=parse(x['response'])
            print('---',fam,r.view,r.language,'|',r.prompt[1]['content'][:160].replace('\n',' | '))
            print('  RESP',json.dumps(resp['answer']) if resp else x['response'][:100],' GOLD',json.dumps(json.loads(r.gold_response)['answer']), ' facts',r.world['facts'])
```