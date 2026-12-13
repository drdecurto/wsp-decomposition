```python
# Summarize failure mechanisms and inspect concise excerpts by language/category.
import json,collections,re,os,shutil
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
byid={r['id']:r for r in rows}
print('failure x lang')
ct=collections.Counter((g['language'],g['failure'] or 'correct') for g in gens)
for lang in sorted(set(g['language'] for g in gens)):
    print(lang,{k[1]:v for k,v in ct.items() if k[0]==lang})
print('\nrepresentative failures:')
shown=collections.Counter()
for g in gens:
    if g['correct']:continue
    key=(g['language'],g['failure'])
    if shown[key]>=1:continue
    shown[key]+=1
    r=byid[g['id']]
    print('\n',g['id'],g['language'],g['group_id'],'gold',r['answer_number'],'failure',g['failure'],'tokens',g['completion_tokens'],'finish',g['finish_reason'])
    print(repr(g['response'][-500:]))
# Correct long outputs and repeated patterns
print('\nno answer failures all concise:')
for g in gens:
    if g['failure']=='no_answer_line':
        print(g['language'],g['group_id'],g['completion_tokens'],repr(g['response'][-180:]))
# Move my metadata from accidental nested path to canonical work.
nested=work+'/runs/ockimi_mgsm_v5/work'
for fn in ['baseline_ids.json','baseline_groups.json']:
    if os.path.exists(nested+'/'+fn):shutil.copy2(nested+'/'+fn,work+'/'+fn)
json.dump([g['id'] for g in gens if not g['correct']],open(work+'/baseline_fail_ids.json','w'))
open(work+'/notes.md','w').write('Baseline original pass1: 512 practice instances (47 groups), acc .7871 (403/512). Failures: wrong 65, cut 19, no_answer 24, unparsable 1. Lang weakest sw .543 te .587 ru .674. Mean 198 tokens, cut .0371.\n')
```