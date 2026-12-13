```python
# Did the edit change answer format at all? compare answer strings orig vs s3
def ans(t):
    a=re.search(r'"answer":\s*(\{[^}]*\})',t or ''); return re.sub(r'\s+','',a.group(1)) if a else None
O=[json.loads(l) for l in open('gen_4_original.jsonl')]; S=[json.loads(l) for l in open('gen_4_s3.jsonl')]
ch=[(o['id'],ans(o['response']),ans(s['response'])) for o,s in zip(O,S) if ans(o['response'])!=ans(s['response'])]
print(len(ch)); [print(x[1][:50],'->',x[2][:50] if x[2] else None) for x in ch[:15]]
print(sum('/' in (ans(o['response']) or '') for o in O), sum('/' in (ans(s['response']) or '') for s in S))
```