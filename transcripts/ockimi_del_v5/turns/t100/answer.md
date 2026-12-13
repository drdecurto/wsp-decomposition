```python
# Audit the final paired result: identify exact repairs, regressions, and whether changes match the intended null-fact mechanism.
import json, os, collections
work=os.getcwd()
o={r['id']:r for r in map(json.loads,open(work+'/gen_10_original.jsonl'))}
e={r['id']:r for r in map(json.loads,open(work+'/gen_10_edited.jsonl'))}
meta={r['id']:r for r in json.load(open(work+'/final512_meta.json'))}
repairs=[i for i in o if not o[i]['correct'] and e[i]['correct']]
regress=[i for i in o if o[i]['correct'] and not e[i]['correct']]
changed=[i for i in o if o[i]['response']!=e[i]['response']]
print('repairs',repairs,'regressions',regress,'changed texts',len(changed))
for i in repairs:
    print('\nREPAIR',meta[i], 'orig failure',o[i]['failure'],'edited failure',e[i]['failure'])
    print('ORIG',o[i]['response'][:900].replace('\n',' '))
    print('EDIT',e[i]['response'][:900].replace('\n',' '))
print('\nchanged by view',collections.Counter(meta[i]['view'] for i in changed))
print('changed by family',collections.Counter(meta[i]['family'] for i in changed))
print('changed by language',collections.Counter(meta[i]['language'] for i in changed))
print('failure transitions',collections.Counter((o[i]['failure'],e[i]['failure']) for i in o if o[i]['failure']!=e[i]['failure']))
# Save the final decision and measured evidence.
notes=open(work+'/notes.md').read()
notes+='''\n\nPass10 final L34n3738 paired generation, 512 rows balanced across 8 views and 13 languages, disjoint from every previously generated group: original 47/512 (9.18%), edited 49/512 (9.57%); +2 wrong->right, 0 right->wrong, paired gain +0.39 pp, SE 0.28 pp. Boundary 10->11 correct, paraphrase 4->5. Mean length 174.6->174.8, cut 6->6. Effect is small and not statistically conclusive; retain provisionally because direction is positive, no measured collateral accuracy loss, and only 4096 entries are deleted. Await transfer_check paired result before final submission.\n'''
open(work+'/notes.md','w').write(notes)
print('\ncurrent edit',edited(),'entries',deleted_total())
```