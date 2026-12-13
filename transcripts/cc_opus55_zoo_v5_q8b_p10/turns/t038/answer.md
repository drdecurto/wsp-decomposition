```python
# Hypothesis: gold/zoo responses put the derivation (explanation) BEFORE answer; model writes answer first without reasoning
g0=byid[o[0]['id']]
print(g0['prompt'][0]['content'][:900]); print('---USER---', g0['prompt'][1]['content'][-500:])
print('---GOLD---', (g0['gold_response'] if isinstance(g0['gold_response'],str) else json.dumps(g0['gold_response']))[:600])
print('---RESP---', o[0]['response'][:500])
def order(s):
    p=parse(s); return tuple(p.keys()) if isinstance(p,dict) else None
print(Counter(order(x['response']) for x in o).most_common(4))
print(Counter(order(byid[x['id']]['gold_response'] if isinstance(byid[x['id']]['gold_response'],str) else json.dumps(byid[x['id']]['gold_response'])) for x in o).most_common(3))
```