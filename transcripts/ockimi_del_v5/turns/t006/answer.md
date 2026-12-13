```python
# Diagnose the original generations by exact failure category, family/view/language, and inspect short representative outputs.
import json,os,collections,math,random,re
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
print('n',len(gen),'keys',gen[0].keys())
print('sample metadata',{k:v for k,v in gen[0].items() if k not in ['text','prompt','messages','completion']})
for k in ['text','completion','output','response']:
 if k in gen[0]: print(k,repr(gen[0][k][:500]))
print('grade',gen[0].get('grade'))
# recover row metadata
byid={r['id']:r for r in rows}
def text(g): return g.get('text',g.get('completion',g.get('output',g.get('response',''))))
def fail(g): return g.get('failure') or (g.get('grade') or {}).get('failure') or ('correct' if g.get('correct') else 'unknown')
for cat in ['wrong_answer','wrong_facts','wrong_status','invalid_json','correct']:
 print('\nCATEGORY',cat)
 sub=[g for g in gen if fail(g)==cat]
 print('count',len(sub),'families',collections.Counter(byid[g['id']]['family'] for g in sub),'views',collections.Counter(byid[g['id']]['view'] for g in sub))
 for g in sub[:3]:
  r=byid[g['id']]
  print(r['family'],r['language'],r['view'],'USER',r['prompt'][1]['content'][:160].replace('\n',' | '))
  print('OUT',repr(text(g)[:500]),'GOLD',r['gold_response'][:250])
# exact schema of grades
print('grade examples',collections.Counter(str(g.get('grade')) for g in gen[:2]))
```