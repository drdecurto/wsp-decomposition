```python
# Check whether the forward artifacts expose enough per-token information to localize the output-contract circuit; save concise diagnostics.
import os, json, numpy as np, collections, re, math
print('fwd files',[(d,os.listdir(d)) for d in ['fwd_4','fwd_5']])
# Summarize generated outputs by exact schema and answer formatting at each strength.
def parse(s):
    try:return json.loads(s)
    except:return None
for label,fn in [('orig','gen_6_original.jsonl'),('s1','gen_6_s1.jsonl'),('s2','gen_6_s2.jsonl'),('s3','gen_6_s3.jsonl'),('s4','gen_6_s4.jsonl')]:
    gg=[json.loads(x) for x in open(fn)]
    stats=collections.Counter()
    for g in gg:
        p=parse(g['response']); r=rbyid[g['id']]
        if p is None: stats['invalid']+=1;continue
        stats['valid']+=1
        if set(p)=={'status','answer','facts','explanation'}:stats['keys_exact']+=1
        if p.get('status')==json.loads(r['gold_response'])['status']:stats['status_ok']+=1
        if p.get('facts')==json.loads(r['gold_response'])['facts']:stats['facts_exact']+=1
        if p.get('answer')==json.loads(r['gold_response'])['answer']:stats['answer_exact']+=1
        if isinstance(p.get('answer'),dict):
            for v in p['answer'].values():
                if isinstance(v,str) and '/' in v:stats['has_fraction']+=1
                if isinstance(v,str) and '.' in v:stats['has_decimal']+=1
    print(label,stats)
# Locate all problem families and representative prompt/gold pairs in transfer check for mechanism generalization.
for fam in ['rectangle','system','workrate']:
    r=next(r for r in trans if r['family']==fam and r['view']=='base')
    print('\n',fam,r['prompt'][1]['content'][:600], '\nGOLD',r['gold_response'])
# Append notes
open('notes.md','a').write('\nSweep 6 v2all top8 on 128: original 20/128 (15.62%); strengths 1/2/3/4/-2 = 21/24/20/18/21 correct. Strength 2 +4 net, all wrong->right, mostly boundary status/facts; strengths >=3 cause JSON/schema degeneration. Teacher forcing late8 v2mined improved mean gold logprob by 0.235 nats/token.\n')
print('notes updated')
```