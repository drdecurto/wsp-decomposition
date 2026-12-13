```python
# Hypothesis: late-MLP deltas alone barely change outputs, so a dense teacher-forced component screen is needed to localize where training changed gold-token logits.
import os,json,glob,collections,numpy as np
# Inspect a paired sweep output to assess causal effect size and formatting changes.
g0={g['id']:g for g in [json.loads(x) for x in open(WORK+'/gen_3_original.jsonl')]}
g1={g['id']:g for g in [json.loads(x) for x in open(WORK+'/gen_3_s1.jsonl')]}
changed=[i for i in g0 if g0[i]['response']!=g1[i]['response']]
print('changed responses',len(changed),'of',len(g0))
for i in changed[:4]:
    print('\n',i,byid[i]['family'],byid[i]['language'])
    print('orig',g0[i]['response'][:300].replace('\n',' '))
    print('edit',g1[i]['response'][:300].replace('\n',' '))
# Build held-out TF set: 192 prompts, balanced by family/view/lang, including successes and failures.
hold_rows=[r for r in pr if r['group_id'] in hold_groups]
# 24 per family, greedy language/view balance from 6 core families
thold=[]
for fam in sorted(set(r['family'] for r in hold_rows)):
    pool=[r for r in hold_rows if r['family']==fam and r['view']!='units']
    chosen=[];lc=collections.Counter();vc=collections.Counter();rem=pool[:]
    while len(chosen)<32 and rem:
        r=min(rem,key=lambda x:(lc[x['language']],vc[x['view']],x['id']))
        chosen.append(r);rem.remove(r);lc[r['language']]+=1;vc[r['view']]+=1
    thold+=chosen
items=[{'id':r['id'],'completion':'gold'} for r in thold]
json.dump(items,open(WORK+'/tf_hold_items.json','w'))
json.dump([r['id'] for r in thold],open(WORK+'/tf_hold_ids.json','w'))
print('TF items',len(items),'families',collections.Counter(r['family'] for r in thold),'views',collections.Counter(r['view'] for r in thold))
print('tokens estimate chars',sum(len(r['gold_response'])+sum(len(m['content']) for m in r['prompt']) for r in thold))
```