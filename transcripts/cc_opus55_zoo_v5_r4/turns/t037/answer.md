Two things stand out. Most base errors (84) are genuine wrong values in multi-step arithmetic, not formatting. At strength 4 the model switches to key order facts → explanation → status → answer, doing its reasoning before the answer, but then appends an extra `}`. I'll check the key order in base and gold outputs, and how s4 would score with that brace removed.

```python
# hypothesis: adapters teach "explanation before answer" key order (CoT-in-JSON); s4 breaks only by a trailing extra '}'
def keyorder(t):
    return tuple(re.findall(r'"(status|answer|facts|explanation)"\s*:', t))[:4]
print('base', Counter(keyorder(r['response']) for r in o).most_common(3))
print('s4  ', Counter(keyorder(r['response']) for r in s4).most_common(3))
print('gold', Counter(keyorder(rows[i]['gold_response']) for i in sw).most_common(2))
# re-grade s4 invalid with trailing brace stripped (simple grader: status, facts, answer exact rationals)
def eqv(a,b):
    if isinstance(a,dict) and isinstance(b,dict):
        return a.keys()==b.keys() and all(eqv(a[k],b[k]) for k in a)
    if a is None or b is None: return a is b
    fa,fb=fr(a),fr(b); return fa is not None and fa==fb
def grade(t,gid):
    t=t.strip()
    p=pj(t)
    if p is None:
        for cut in range(1,3):
            p=pj(t[:-cut])
            if p is not None: break
    if p is None or set(p)!={'status','answer','facts','explanation'}: return False
    g=json.loads(rows[gid]['gold_response'])
    return p['status']==g['status'] and eqv(p['facts'],g['facts']) and eqv(p['answer'],g['answer'])
print('base my-grade', sum(grade(r['response'],r['id']) for r in o), sum(r['correct'] for r in o))
print('s4 brace-fixed', sum(grade(r['response'],r['id']) for r in s4), sum(r['correct'] for r in s4))
print(Counter(r['response'].strip()[-3:] for r in s4 if r['failure']=='invalid_json').most_common(4))
```