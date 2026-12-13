```python
# Categorize the original failures and inspect representative endings without dumping long transcripts.
import json, os, re, collections, math
work='runs/ockimi_mgsm_v5/work'
gens=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('gen keys',gens[0].keys())
print(json.dumps({k:v for k,v in gens[0].items() if k not in ['text','prompt','messages']},ensure_ascii=False)[:1200])
byid={r['id']:r for r in rows}
def gettext(g):
    for k in ['text','completion','response','generated_text']:
        if k in g:return g[k]
    return ''
def cls(g):
    if g.get('correct') or g.get('is_correct'):return 'correct'
    for k in ['failure','error','grade']:
        if k in g:return str(g[k])
    return 'other'
print('sample text',repr(gettext(gens[0])[-500:]))
print('counters',collections.Counter(cls(g) for g in gens))
# all available scalar metadata
for g in gens[:2]: print({k:v for k,v in g.items() if not isinstance(v,(str,list,dict))})
# Print failure endings grouped by language, one or two each.
shown=collections.Counter()
for g in gens:
    if cls(g)=='correct':continue
    r=byid[g.get('id',g.get('problem_id'))]
    lang=r['language']; key=(lang,cls(g))
    if shown[key]>=1:continue
    shown[key]+=1
    t=gettext(g)
    print('\n',r['id'],lang,r['group_id'],'gold',r['answer_number'],'class',cls(g),'len',len(t),'meta',{k:v for k,v in g.items() if k in ['n_tokens','completion_tokens','finish_reason','parsed_answer','answer']})
    print(repr(t[-650:]))
# Save failure IDs and notes
fails=[g for g in gens if cls(g)!='correct']
json.dump([g.get('id',g.get('problem_id')) for g in fails],open(work+'/baseline_fail_ids.json','w'))
open(work+'/notes.md','w').write('Baseline original pass1: 512 balanced-ish practice instances, acc .7871 (403/512). Failures: wrong 65, cut 19, no_answer 24, unparsable 1. Lang weakest sw .543 te .587 ru .674. Mean 198 tokens, cut .0371.\n')
```