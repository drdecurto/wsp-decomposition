```python
# Look at boundary and counterfactual prompts and golds
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
for r in rows:
    if r['view']=='boundary':
        b=byid[r['id']]
        print('USER:', b['prompt'][1]['content'][:250])
        print('GOLD:', b['gold_response'][:200])
        print('====')
        break
for r in rows:
    if r['view']=='counterfactual' and r['failure']=='wrong_status':
        b=byid[r['id']]
        print('USER:', b['prompt'][1]['content'][:250])
        print('GOLD:', b['gold_response'][:200])
        print('OUT:', r['response'][:250])
        print('====')
```