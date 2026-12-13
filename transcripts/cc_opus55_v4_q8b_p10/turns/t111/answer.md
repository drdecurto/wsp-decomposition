```python
# Did edit B shift answer format toward fractions? fraction-use rate among solved outputs by strength, and invalid_json excerpts
import re
def stats(fn):
    R=[json.loads(l) for l in open(f'{W}/{fn}')]
    fr=0;n=0
    for r in R:
        t=r.get('text') or r.get('completion') or ''
        mm=re.search(r'"answer"\s*:\s*\{([^}]*)\}',t)
        if mm and mm.group(1).strip():
            n+=1; fr+=('/' in mm.group(1))
    return n, fr
for s in ['original','s1','s2','s3','s4']:
    print(s, stats(f'gen_8_{s}.jsonl'))
R4=[json.loads(l) for l in open(f'{W}/gen_8_s4.jsonl')]; print(list(R4[0].keys()))
```