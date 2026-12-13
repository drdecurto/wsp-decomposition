```python
# Hypothesis: a stronger null-gate dose is needed, while many other failures are exact-format or arithmetic errors; quantify both to allocate the final passes.
for s in ['original','edited']:
    gg=loadgen(W+f'/gen_6_{s}.jsonl'); print('\nGEN6',s)
    for g in gg: print(g['id'],g['correct'],g['failure'],g['response'][:700].replace('\n',' '))
# Compact baseline breakdown
for field in ['family','language','view']:
    print('\nBY',field)
    for val in sorted(set(prac[g['id']][field] for g in g1)):
        z=[g for g in g1 if prac[g['id']][field]==val]
        print(val,len(z),sum(g['correct'] for g in z),dict(Counter(g['failure'] for g in z)))
# Parse responses and categorize wrong answers/facts without assuming grade internals.
def parse(g):
    try:return json.loads(g['response'])
    except:return None
sub=Counter(); examples=defaultdict(list)
for g in g1:
    if g['correct']: continue
    r=prac[g['id']]; o=parse(g)
    try: gold=json.loads(r['gold_response'])
    except: continue
    if not isinstance(o,dict): sub['unparsed']+=1;continue
    if g['failure']=='wrong_facts':
        gf=gold.get('facts',{}); of=o.get('facts',{})
        if not isinstance(of,dict):sub['facts_nonobj']+=1;continue
        nullkeys=[k for k,v in gf.items() if v is None]
        if nullkeys and all(of.get(k)=='?' for k in nullkeys): cat='question_for_null'
        elif nullkeys and any(of.get(k) is not None for k in nullkeys):cat='other_missing_fact'
        elif all(str(of.get(k))==str(v) for k,v in gf.items()):cat='fact_string_type_only'
        else:cat='other_fact_value'
        sub[cat]+=1; examples[cat].append(g)
    elif g['failure']=='wrong_answer':
        ga=gold.get('answer',{}); oa=o.get('answer',{})
        if not isinstance(oa,dict):sub['answer_nonobj']+=1;continue
        if set(oa)!=set(ga):cat='answer_keys'
        elif all(str(oa.get(k))==str(v) for k,v in ga.items()):cat='answer_string_type_only'
        elif any(isinstance(oa.get(k),(float,int)) for k in ga):cat='numeric_answer_wrong_value'
        elif any('/' not in str(oa.get(k)) and '/' in str(v) for k,v in ga.items()):cat='decimal_instead_fraction'
        else:cat='other_wrong_answer'
        sub[cat]+=1;examples[cat].append(g)
    else:sub[g['failure']]+=1
print('\nSUBTYPES',sub)
for cat,gg in examples.items():
    print('\n',cat,len(gg))
    for g in gg[:3]: print(prac[g['id']]['family'],prac[g['id']]['view'],g['response'][:350].replace('\n',' '))
print('\nNULL EVAL',len(json.load(open(W+'/null_eval_ids.json'))),json.load(open(W+'/null_eval_ids.json'))[:5])
print('TF_ITEMS',open(W+'/tf_items.json').read()[:800])
```