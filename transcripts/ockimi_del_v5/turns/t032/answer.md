```python
# Characterize failures by family/view and compare responses with gold to find a repairable systematic mechanism.
P='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows=[json.loads(x) for x in open(P)]
byid={r['id']:r for r in rows}
print('practice keys',rows[0].keys(),'families',pd.Series([r['family'] for r in rows]).value_counts().to_dict())
print('views',pd.Series([r['view'] for r in rows]).value_counts().to_dict())
print('diag categories',open(W+'/diag_categories.json').read()[:3000])
g1=[json.loads(x) for x in open(W+'/gen_1.jsonl')]
print('gen1 n',len(g1),'keys',g1[0].keys())
print(pd.crosstab([r['family'] for r in g1],[r['failure'] if r['failure'] else 'correct' for r in g1]).to_string())
print('\nExamples wrong answer:')
n=0
for r in g1:
    if r['failure']=='wrong_answer' and n<8:
        p=byid[r['id']]
        print('\n',r['id'],r['family'],r['language'],r['view'],'world',p['world'])
        print('GOLD',json.dumps(p['gold_response'],ensure_ascii=False)[:600])
        print('OUT ',r['response'][:600]); n+=1
```