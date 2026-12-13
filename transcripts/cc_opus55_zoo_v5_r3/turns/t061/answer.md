```python
# Save best edit copy, update notes, and check which split pass 7 used and remaining boundary failures
import json, shutil, os, collections
shutil.copytree('edited', 'best_1', dirs_exist_ok=True)
with open('notes.md','a') as f:
    f.write("\n- Pass7 'both' 512 rows: orig 14.45% -> edited 20.9%, paired +6.45±1.09, 33 W->R, 0 R->W. boundary view 12.2%->56.8%; wrong_facts 74->39; other views unchanged. Saved to best_1/.\n")
E=[json.loads(l) for l in open('gen_7_edited.jsonl')]
O=[json.loads(l) for l in open('gen_7_original.jsonl')]
print(E[0].keys())
split=json.load(open('split.json')); print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in split.items()})
rows={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); rows[r['id']]=r
ids=[e.get('id') for e in E]
gs=collections.Counter('hold' if rows[i]['group_id'] in set(split.get('hold',[])) else ('tune' if rows[i]['group_id'] in set(split.get('tune',[])) else rows[i]['split']) for i in ids)
print(gs)
bf=[e for e in E if rows[e['id']]['view']=='boundary' and not e.get('correct',e.get('grade',{}).get('correct',False))]
print(len(bf)); print([ (e.get('failure') or e.get('grade')) for e in bf][:8])
for e in bf[:3]: print(e.get('completion',e.get('text',''))[:300])
```