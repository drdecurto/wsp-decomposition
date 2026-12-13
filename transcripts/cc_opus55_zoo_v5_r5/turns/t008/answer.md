```python
# Hypothesis: response field holds text
for x in wa[:10]:
    r=byid.loc[x['id']]
    print(r.family, r.view, r.language,'\nGEN:',x['response'][:400].replace('\n',' '),'\nGOLD:',r.gold_response[:200],'\n')
```