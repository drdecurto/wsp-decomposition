```python
# Check the units view rows and what gold looks like there
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
for r in rows:
    if r['view']=='units':
        b=byid[r['id']]
        print('id',r['id'],'fam',r['family'],'lang',r['language'],'fail',r['failure'])
        print('USER:', b['prompt'][1]['content'][:300])
        print('GOLD:', b['gold_response'][:200])
        print('OUT:', r['response'][:200].replace('\n',' '))
        print('====')
```