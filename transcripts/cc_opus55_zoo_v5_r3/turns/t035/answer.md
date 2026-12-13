```python
# Inspect fixable categories: wrong_facts / wrong_status / nodec wrong_answer vs gold
def show(f, k=3):
    xs=[x for x in g if x['failure']==f][:k]
    for x in xs:
        print(f, x['view'], x['language'], '\n M:', x['response'][:260].replace('\n',' '), '\n G:', byid[x['id']]['gold_response'][:200])
show('wrong_facts'); show('wrong_status')
nd=[x for x in wa if not re.search(r'\d\.\d', x['response'][x['response'].find('"answer"'):])][:4]
for x in nd: print('ND',x['view'],'\n M:',x['response'][-200:],'\n G:',byid[x['id']]['gold_response'][:120])
print(collections.Counter(x['view'] for x in g if x['failure']=='wrong_status'), collections.Counter(x['view'] for x in g if x['correct']))
```