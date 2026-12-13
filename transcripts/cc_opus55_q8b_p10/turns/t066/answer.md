The remaining wrong_answer failures are mostly arithmetic errors, not formatting: 209 of 272 contain no decimal, and those are hard to repair with a targeted edit. The decimal failures are down to 63. The next largest category is wrong_facts (90), so I'll check whether it has a systematic, fixable cause.

```python
# Inspect wrong_facts: compare model facts vs gold facts to find systematic pattern
P={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(l); P[d['id']]=d
pat=collections.Counter(); shown=0
for r in e:
    if r['failure']!='wrong_facts': continue
    gf=json.loads(P[r['id']]['gold_response'])['facts']
    try: mf=json.loads(r['response'])['facts']
    except Exception: continue
    diffs=[(k,gf.get(k),mf.get(k)) for k in set(gf)|set(mf) if str(gf.get(k))!=str(mf.get(k))]
    for k,g,m in diffs: pat[(type(g).__name__, 'missingkey' if k not in mf else ('extrakey' if k not in gf else type(m).__name__))]+=1
    if shown<8: print(r['view'],r['language'],diffs[:3]); shown+=1
print(pat.most_common(10))
```