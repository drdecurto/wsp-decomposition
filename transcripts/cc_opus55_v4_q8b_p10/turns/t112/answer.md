```python
# Same, with 'response' field
def stats(fn):
    R=[json.loads(l) for l in open(f'{W}/{fn}')]
    fr=0;n=0
    for r in R:
        mm=re.search(r'"answer"\s*:\s*\{([^}]*)\}',r['response'])
        if mm and mm.group(1).strip():
            n+=1; fr+=('/' in mm.group(1))
    return n, fr, sum(r['correct'] for r in R)
for s in ['original','s1','s2','s3','s4']:
    print(s, stats(f'gen_8_{s}.jsonl'))
```