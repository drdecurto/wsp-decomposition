```python
# Hypothesis: wrong_answer failures are mostly a systematic representation or reasoning issue visible in paired outputs, not random arithmetic.
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
print('gen keys',gen[0].keys())
print(json.dumps({k:v for k,v in gen[0].items() if k not in ('text','prompt')},ensure_ascii=False,indent=1)[:2000])
print('grade/result counter',collections.Counter(str({k:g.get(k) for k in g.keys() if k not in ('text','prompt','id')})[:180] for g in gen[:3]))
# summarize fields and first failing examples by failure
for i,g in enumerate(gen[:2]):
    print('FULL',i,json.dumps(g,ensure_ascii=False)[:3000])
print('fail keys',collections.Counter(g.get('failure') for g in gen))
for fail in ['wrong_answer','wrong_facts','wrong_status','cut_at_max_tokens','invalid_json']:
    print('\n###',fail)
    n=0
    for g in gen:
        if g.get('failure')==fail:
            r=byid[g['id']]
            print(r['family'],r['language'],r['view'],'world',r['world'])
            print('GOLD',r['gold_response'][:500])
            print('PRED',g.get('text','')[:700].replace('\n',' '))
            n+=1
            if n>=5:break
```