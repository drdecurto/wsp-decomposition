```python
# Diagnose whether the small late-layer effect is due to weak output-contract control; inspect the few causal flips.
for a in ['0.5','1','2','3','4']:
    p=work+f'/gen_2_s{a}.jsonl'
    gg=[json.loads(x) for x in open(p)]
    orig={g['id']:g for g in [json.loads(x) for x in open(work+'/gen_2_original.jsonl')]}
    flips=[g for g in gg if g['correct']!=orig[g['id']]['correct']]
    print('strength',a,'response changes',sum(g['response']!=orig[g['id']]['response'] for g in gg),'flips',len(flips))
    for g in flips[:3]:
        print(g['id'],orig[g['id']]['correct'],'->',g['correct'],g['failure'],'OUT',g['response'][:220].replace('\n',' '))
# Decode-token facts: which tokens encode exact rational syntax, null, status and decimals?
for s in ['/', 'null', '?', 'solved', 'needs_clarification', 'unbounded', 'infeasible', '"answer"', '"facts"', 'explanation']:
    print(repr(s),tok.encode(s).ids)
```