```python
# Hypothesis: wrong_answer failures are mostly format (decimal vs exact fraction) rather than math; inspect
P=[json.loads(l) for l in open(f'{PRACTICE}/practice.jsonl')]
byid={r['id']:r for r in P}
print(len(P), Counter(r.get('split') for r in P), Counter(r['family'] for r in P))
wa=[x for x in o if x['failure']=='wrong_answer']
import re
for x in wa[:6]:
    g=byid[x['id']]
    ga=json.loads(g['gold_response'])['answer'] if isinstance(g['gold_response'],str) else g['gold_response']['answer']
    try: ra=json.loads(x['response'])['answer']
    except Exception: ra=x['response'][:150]
    print(x['family'],x['language'],x['view'],'| gold',ga,'| resp',str(ra)[:150])
```