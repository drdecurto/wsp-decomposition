```python
# Look at answer strings in failing gen_1 outputs vs gold
G=[json.loads(l) for l in open('gen_1.jsonl')]
print(G[0].keys())
bad=[g for g in G if not g.get('correct')]
for g in bad[:12]:
    t=g.get('text') or g.get('response'); 
    a=re.search(r'"answer":\s*(\{[^}]*\})',t or '')
    print(g['id'][:30], a.group(1)[:80] if a else (t or '')[:80].replace('\n',' '), '| gold', json.dumps(json.loads(byid[g['id']]['gold_response'])['answer']))
```