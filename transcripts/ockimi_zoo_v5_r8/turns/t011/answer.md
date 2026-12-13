```python
# Quantify exact-string versus numeric contract errors and arithmetic/modeling errors; inspect concise per-family examples.
for g in gen:
    r=rmap[g['id']]; g['out']=g['response']
    try:g['json']=json.loads(g['response'])
    except:g['json']=None
print('correct by family',pd.DataFrame([{'family':g['family'],'correct':g['correct'],'failure':g['failure']} for g in gen]).groupby('family').agg(n=('correct','size'),acc=('correct','mean')).to_string())
print('cross family/failure')
print(pd.crosstab([g['family'] for g in gen],[g['failure'] or 'correct' for g in gen]).to_string())
# Inspect wrong answer outputs with correct parsed facts and status, categorized by answer numeric/string shape
cats=collections.Counter()
examples={}
for g in gen:
    if g['correct'] or not g['json']:continue
    r=rmap[g['id']]; ref=gold(r); o=g['json']; cat=g['failure']
    if cat=='wrong_answer':
        vals=list((o.get('answer') or {}).values())
        if any(isinstance(x,(int,float)) for x in vals): sub='numeric_json_answer'
        elif any(isinstance(x,str) and ('.' in x) for x in vals): sub='decimal_string'
        elif r['family']=='product':sub='product_model'
        else:sub='arithmetic_or_other'
        cats[(r['family'],sub)]+=1;examples.setdefault((r['family'],sub),g)
print('wrong answer subcategories',cats)
for k,g in examples.items():
    r=rmap[g['id']]; print('\n',k,r['language'],r['view']);print('prompt',r['prompt'][1]['content'][:300].replace('\n',' '));print('gold',r['gold_response'][:260]);print('out',g['response'][:550].replace('\n',' '))
# Correct example each family
for f in sorted(set(r['family'] for r in pr)):
    g=next((g for g in gen if g['family']==f and g['correct']),None)
    if g: print('\nCORRECT',f,g['response'][:500].replace('\n',' '))
```