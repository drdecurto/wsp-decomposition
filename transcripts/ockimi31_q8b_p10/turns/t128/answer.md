```python
# Re-analyze the full baseline by failure mechanism, separating content errors from exact-JSON formatting errors.
prac=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
P={r['id']:r for r in prac}
B=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('practice',len(prac),'families',pd.Series([r['family'] for r in prac]).value_counts().to_dict())
print('baseline failures',pd.Series([r['failure'] or 'correct' for r in B]).value_counts().to_dict())
print('by family\n',pd.DataFrame(B).groupby('family').correct.agg(['sum','count','mean']).round(3))
print('by view\n',pd.DataFrame(B).groupby('view').correct.agg(['sum','count','mean']).round(3))
print('by lang\n',pd.DataFrame(B).groupby('language').correct.agg(['sum','count','mean']).round(3))
for i,r in enumerate(B[:5]):
    print('\nID',r['id'],r['family'],r['view'],'gold',P[r['id']]['gold_response'][:800], '\nGEN',r['response'][:800])
# Structural normalizations to identify what would remain wrong if only formatting were fixed.
def parse_resp(s):
    try:return json.loads(s)
    except:return None
cnt=Counter(); examples={}
for r in B:
    g=json.loads(P[r['id']]['gold_response']); o=parse_resp(r['response']); fam=r['family'];view=r['view']
    if r['correct']:continue
    key=(r['failure'],view,fam)
    cnt[key]+=1;examples.setdefault(key,r['id'])
print('\nTop failure/view/family',cnt.most_common(30))
for cat in ['wrong_facts','wrong_status','wrong_answer','wrong_schema','invalid_json','cut_at_max_tokens']:
    ids=[r['id'] for r in B if r['failure']==cat][:4]
    for id in ids:
        r=next(x for x in B if x['id']==id)
        print('\nEX',cat,id,r['family'],r['language'],r['view'])
        print('GOLD',P[id]['gold_response'][:500].replace('\n',' '))
        print('OUT ',r['response'][:500].replace('\n',' '))
```