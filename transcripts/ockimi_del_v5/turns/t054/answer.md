```python
# Inspect exact response changes from the decimal6 edit and compare predicted versus realized numeric formats.
O=[json.loads(x) for x in open(W+'/gen_7_original.jsonl')]; E=[json.loads(x) for x in open(W+'/gen_7_edited.jsonl')]
changes=[(a,b) for a,b in zip(O,E) if a['response']!=b['response']]
print('changed',len(changes),'token delta',sum(b['completion_tokens']-a['completion_tokens'] for a,b in zip(O,E)))
for a,b in changes[:15]:
    print('\n',a['id'],a['family'],a['language'],a['view'],a['failure'],b['failure'])
    print('O',a['response'][:450].replace('\n',' '));print('E',b['response'][:450].replace('\n',' '))
# compare answer values and whether any decimal switched to rational
for a,b in zip(O,E):
    if a['response']==b['response']:continue
    oa=tryjson(a['response']).get('answer',{}); eb=tryjson(b['response']).get('answer',{})
    if oa!=eb: print('ANSWER CHANGE',a['id'],oa,'=>',eb)
# Which candidates were actually changed in generated outputs? summarize by language/family
print('change crosstab',pd.crosstab([a['family'] for a,b in changes],[a['language'] for a,b in changes]).to_string())
```