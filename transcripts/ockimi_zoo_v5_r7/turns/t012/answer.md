```python
# Hypothesis: most baseline errors are contract violations (numeric JSON values and decimal expansions), so adapter components controlling late output formatting should carry much of the gain.
import json, collections, math
parsed=[]; fail_stats=collections.Counter(); examples=collections.defaultdict(list)
for g in gen:
    r=byid[g['id']]; text=g['response']
    try: p=json.loads(text); gold=json.loads(r['gold_response'])
    except Exception: continue
    rec={'family':r['family'],'view':r['view'],'language':r['language'],'correct':g['correct']}
    if isinstance(p,dict) and isinstance(gold,dict):
        rec['answer_value_types']=str({k:type(v).__name__ for k,v in p.get('answer',{}).items()}) if isinstance(p.get('answer'),dict) else 'non_dict'
        rec['fact_value_types']=str({k:type(v).__name__ for k,v in p.get('facts',{}).items()}) if isinstance(p.get('facts'),dict) else 'non_dict'
        rec['same_status']=p.get('status')==gold.get('status')
        rec['same_answer_obj']=p.get('answer')==gold.get('answer')
        rec['same_facts_obj']=p.get('facts')==gold.get('facts')
        rec['keys']=tuple(sorted(p.keys()))
    parsed.append(rec)
print('answer types',collections.Counter(x.get('answer_value_types') for x in parsed).most_common(12))
print('fact types',collections.Counter(x.get('fact_value_types') for x in parsed).most_common(12))
print('status match',collections.Counter(x.get('same_status') for x in parsed))
print('answer exact',collections.Counter(x.get('same_answer_obj') for x in parsed))
print('keys',collections.Counter(x.get('keys') for x in parsed))
print('by family', {f:(sum(x['correct'] for x in gen if x['family']==f),sum(x['family']==f for x in gen)) for f in sorted(set(x['family'] for x in gen))})
print('\nRepresentative parsed responses:')
for fail in ['wrong_answer','wrong_facts','wrong_status']:
    print('\n',fail)
    for g in [x for x in gen if x['failure']==fail][:3]:
        print(g['family'],g['language'],g['view'],g['response'][:600].replace('\n',' '))
# Zoo tensor inventory
ats=adapter_tensors(ADAPTERS[0])
print('\nzoo tensors',len(ats),ats[:12])
B,A,scale=adapter_factors(ADAPTERS[0],ats[0]); print('factor shapes',B.shape,A.shape,'scale',scale)
```