The failure mechanism is clear. Now let me build teacher-forced probes that isolate the **'/' (exact fraction) vs '.' (rounded decimal) decision** at answer-value positions, plus control positions (facts values), then run pass 2.```python
# Add facts-value control items; save final item list for teacher-forced pass 2
import json, re, collections
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
items=json.load(open(WORK+'/tf1_items.json'))
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
byg={g['id']:g for g in G}
added=0
for it in list(items):
    if it['tag'].split('|')[0]!='intpart': continue
    mt=byg[it['id']]['response']
    # find a facts value: pattern "key": "123 or "key": 123 inside facts block
    m=re.search(r'"facts"\s*:\s*\{(.*)\}\s*,?\s*"explanation"', mt, re.S)
    if not m: continue
    fm=re.search(r':\s*"?(-?\d+)', m.group(1))
    if not fm: continue
    cut=m.start(1)+fm.start(1)+ (0 if mt[m.start(1)+fm.start(1)]!=':' else 0)
    # position right after ': "' or ': ' opening, before the digits; use value-start absolute pos
    vpos=m.start(1)+fm.start(1)
    prefix=mt[:vpos]
    items.append({'id':it['id'],'completion':prefix,'tag':'factspre|%s'%it['tag']})
    # also after the integer digits of that facts value
    items.append({'id':it['id'],'completion':prefix+fm.group(1),'tag':'factsint|%s'%it['tag']})
    added+=2
json.dump(items,open(WORK+'/tf1_items.json','w'))
print('items now',len(items),'added',added)
print(dict(collections.Counter(i['tag'].split('|')[0] for i in items)))
# save the model prefixes map for later reference
json.dump({g['id']:g['response'] for g in G},open(WORK+'/gen1_responses.json','w'))
```