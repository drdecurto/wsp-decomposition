The edit gives +8.8 ± 2.2 points overall on fresh problems. Next I'll split the result into transfer and practice rows and look at the new failure types (wrong_facts went up, plus some schema/JSON errors).

```python
# Hypothesis: gain holds on transfer families separately; new wrong_facts/schema failures come from a specific pattern (e.g. key order / null facts)
o=[json.loads(l) for l in open(f'{W}/gen_7_original.jsonl')]; e=[json.loads(l) for l in open(f'{W}/gen_7_edited.jsonl')]
print(o[0].keys())
tcs=set(tc)
def acc(L,S): v=[x for x in L if x['id'] in S]; return sum(bool(x.get('correct')) for x in v)/len(v)
import math
for name,S in [('transfer',tcs),('practice',set(hp))]:
    oo={x['id']:bool(x.get('correct')) for x in o if x['id'] in S}; ee={x['id']:bool(x.get('correct')) for x in e if x['id'] in S}
    d=[ee[i]-oo[i] for i in oo]; m=sum(d)/len(d); se=(sum((x-m)**2 for x in d)/len(d)/len(d))**.5
    print(name, 'orig',round(acc(o,S),3),'edit',round(acc(e,S),3),'diff',round(m,3),'+-',round(se,3), 'w->r',d.count(1),'r->w',d.count(-1))
fam={r['id']:r['family'] for r in rows}
for f in ['rectangle','system','workrate']:
    S={i for i in tc if fam[i]==f}; print(f, round(acc(o,S),3), round(acc(e,S),3))
bad=[x for x in e if x.get('failure') in ('wrong_schema','invalid_json') or (x.get('failures') and any(k in str(x.get('failures')) for k in ['schema','invalid']))]
print(len(bad))
for x in bad[:4]: print(repr(str(x.get('response',x.get('text','')))[-200:]))
```