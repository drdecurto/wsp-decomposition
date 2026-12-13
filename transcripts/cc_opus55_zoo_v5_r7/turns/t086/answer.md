```python
# Original on same rows: units in facts? and count unit suffixes overall
import re
def unit_facts(e):
    try: f=json.loads(e['response'])['facts']
    except: return None
    return any(isinstance(v,str) and re.search(r'\d\s*[a-zA-Z]+$',v) for v in (f or {}).values())
print('edited unit facts', sum(bool(unit_facts(e)) for e in E8), 'orig', sum(bool(unit_facts(O8[e['id']])) for e in E8))
print('practice ho edited', sum(bool(unit_facts(e)) for e in E), 'orig', sum(bool(unit_facts(O[e['id']])) for e in E))
print(Counter(re.findall(r'\d\s*([a-zA-Z]+)"', e['response'][:300])[0] if re.findall(r'\d\s*([a-zA-Z]+)"', e['response'][:300]) else None for e in E8).most_common(6))
```