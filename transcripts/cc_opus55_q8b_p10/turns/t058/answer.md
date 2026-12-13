```python
# save best, note, inspect r->w and wrong_facts patterns
import shutil
shutil.copytree(f'{W}/edited',f'{W}/best_1',dirs_exist_ok=True)
open(f'{W}/notes.md','a').write("\n- Pass6 sweep128 E2: a=.5 +4.7, 1 +7.0(9/0), 1.5 +8.6(16/5), 2 +10.2(16/3); invalid_json from unquoted fractions.\n- Pass7 HELD-OUT hold512 both, E2 a=1.5: 13.1 -> 20.1, +7.0 +- 1.35 (43 w->r, 7 r->w). Saved best_1/. boundary view 15.5->12.1.\n")
O7={g['id']:g for g in rd(f'{W}/gen_7_original.jsonl')}; E7=rd(f'{W}/gen_7_edited.jsonl')
for g in E7:
    if O7[g['id']]['correct'] and not g['correct']: print('RW',g['view'][:6],g['failure'],repr(g['response'][:200]))
wf=[g for g in E7 if g['failure']=='wrong_facts']
print(collections.Counter(g['view'] for g in wf))
for g in wf[:6]:
    o=json.loads(g['response']); print(g['view'][:6],'M',json.dumps(o['facts'])[:120],'| G',json.dumps(json.loads(BY[g['id']]['gold_response'])['facts'])[:120])
```