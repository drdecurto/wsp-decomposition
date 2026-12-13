```python
# Diagnose: read original failures (wrong_answer, wrong_facts)
G1=[json.loads(l) for l in open('gen_1_original.jsonl')]
print(G1[0].keys())
byid=df.set_index('id')
import collections
k=[x for x in G1 if not x.get('correct')]
for x in k[:6]:
    r=byid.loc[x['id']]
    print('---',x.get('failure',x.get('grade')), r['family'], r['view'], r['language'])
    print('OUT:', str(x.get('text',x.get('completion')))[:350]); print('GOLD:', r['gold_response'][:250])
```