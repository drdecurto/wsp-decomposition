```python
import json
# Check v2 vs v4 zoo adapters' effect hypothesis: v4 includes GSM8K-ish data which may teach decimal answers?
# Check what fraction of gold answers in practice data are rational strings vs decimals
p = '$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rat=0; dec=0; n=0
for line in open(p):
    r=json.loads(line)
    if r['split']!='practice': continue
    try:
        g=json.loads(r['gold_response'])
    except Exception:
        continue
    a=g.get('answer')
    if not a: continue
    for k,v in a.items():
        s=str(v); n+=1
        if '/' in s: rat+=1
        elif any(c in s for c in '.eE'): dec+=1
print('gold answers: rational', rat, 'decimal', dec, 'total', n)
```