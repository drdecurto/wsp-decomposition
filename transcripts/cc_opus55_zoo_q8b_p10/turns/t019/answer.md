```python
# Check wrong_facts and wrong_status examples, and whether int facts are accepted in correct responses
c=G1[G1.correct]
print('correct with int facts:', sum('": 'in x.response and re.search(r'"facts":\s*\{[^}]*:\s*\d',x.response) is not None for _,x in c.iterrows()) if (re:=__import__('re')) else 0, len(c))
for f in ['wrong_facts','wrong_status']:
    for _,x in G1[G1.failure==f].sample(3,random_state=0).iterrows():
        r=parse(x.response); gd=json.loads(x.gold_response)
        print(f,x.family,x.view,x.language,'| got',json.dumps(r.get('facts') if r else None)[:150],r.get('status') if r else None,'| gold',json.dumps(gd['facts'])[:150],gd['status'])
```