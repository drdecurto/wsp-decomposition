```python
# Diagnose the dose-response by failure mechanism and compare edits against full-adapter behavior via gold likelihood, without extra generation yet.
import json, os, glob, collections, pandas as pd, numpy as np
for fn in ['gen_2_original.jsonl','gen_2_s2.jsonl','gen_2_s4.jsonl']:
    gg=[json.loads(x) for x in open(fn)]
    print('\n',fn)
    print(pd.crosstab(pd.Series([g['family'] for g in gg]),pd.Series([g['correct'] for g in gg])).to_string())
    # changed cases
    if 'original' not in fn:
        orig={g['id']:g for g in json.load(open('/dev/null'))} if False else {g['id']:g for g in [json.loads(x) for x in open('gen_2_original.jsonl')]}
        for g in gg:
            if g['correct'] and not orig[g['id']]['correct']:
                print('WRONG->RIGHT',g['family'],g['language'],g['view'],'orig:',orig[g['id']]['failure'],'resp:',g['response'][:260].replace('\n',' '))
        for g in gg:
            if not g['correct'] and orig[g['id']]['correct']:
                print('RIGHT->WRONG',g['family'],g['language'],g['view'],'failure',g['failure'],'resp:',g['response'][:180].replace('\n',' '))
# Append notes
open('notes.md','a').write('\nSweep candidate1 on dev128: original .2344; a=-1 .2266; .5 .2344; 1 .2266; 2 .2969 (+.0625 +/- .0309, 12 w->r/4 r->w); 4 .2344. At a=2 boundary .333->.600, units 0->.214, wrong_answer 66->53 but invalid/schema 1->16 total. Suggest useful stronger output/rational formatting but over-strength breaks schema.\n')
# Build teacher-forced items for later comparisons (gold likelihood): group-disjoint, broad 128 dev + 128 confirm.
items=[{'id':r['id'],'completion':'gold'} for r in baseline]
json.dump(items,open('tf_baseline_items.json','w'))
print('tf items',len(items),os.path.abspath('tf_baseline_items.json'))
```