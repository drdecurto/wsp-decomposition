```python
# Hypothesis: wrong_answer failures are mostly a systematic representation or reasoning issue visible in paired outputs, not random arithmetic.
WORK='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work'
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
print('gen keys',gen[0].keys())
for i,g in enumerate(gen[:2]):
    print('FULL',i,json.dumps(g,ensure_ascii=False)[:2500])
print('fail keys',collections.Counter(g.get('failure') for g in gen))
for fail in ['wrong_answer','wrong_facts','wrong_status','cut_at_max_tokens','invalid_json']:
    print('\n###',fail)
    n=0
    for g in gen:
        if g.get('failure')==fail:
            r=byid[g['id']]
            print(r['family'],r['language'],r['view'],'world',r['world'])
            print('GOLD',r['gold_response'][:450])
            print('PRED',g.get('text','')[:650].replace('\n',' '))
            n+=1
            if n>=5:break
```