```python
import json, collections
p='$WSP_ROOT/wsp/practice_v2/'
units_fam=collections.Counter(); units_lang=collections.Counter()
with open(p+'practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['view']=='units':
            units_fam[r['family']]+=1
            units_lang[r['language']]+=1
print(units_fam)
print(units_lang)
```