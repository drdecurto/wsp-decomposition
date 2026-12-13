```python
# Hypothesis: mined x4 gains are concentrated in repairable answer/status mechanisms, while its invalid outputs share a small formatting signature that another zoo component or dose can fix.
import json, os, collections, math
pr={r['id']:r for r in map(json.loads,open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
def rd(p): return {r['id']:r for r in map(json.loads,open(p))}
o=rd(work+'/gen_7_original.jsonl'); e=rd(work+'/gen_7_edited.jsonl')
print('current info',open(work+'/current_edit_info.json').read())
print('keys sample', next(iter(e.values())).keys())
for cat,ids in [('wrong_to_right',[i for i in e if e[i].get('correct') and not o[i].get('correct')]),('right_to_wrong',[i for i in e if o[i].get('correct') and not e[i].get('correct')]),('new_invalid',[i for i in e if e[i].get('failure')=='invalid_json'])]:
 print('\n',cat,len(ids),collections.Counter((pr[i]['family'],pr[i]['view']) for i in ids).most_common(12))
 for i in ids[:5]:
  print(i,pr[i]['family'],pr[i]['language'],pr[i]['view'],'GOLD',pr[i]['gold_response'][:120])
  print(' O',o[i].get('text','')[:220].replace('\n',' '),'|',o[i].get('failure'))
  print(' E',e[i].get('text','')[:260].replace('\n',' '),'|',e[i].get('failure'))
print('\nEdited failure by family',collections.Counter((pr[i]['family'],r.get('failure')) for i,r in e.items() if not r.get('correct')).most_common(20))
```