```python
# Quantify confirmed repairs/regressions and prepare the final dose comparison on disjoint confirmation rows.
import json,collections,glob,os
import numpy as np,pandas as pd,torch
work='$WSP_ROOT/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
O={r['id']:r for r in map(json.loads,open(work+'/gen_9_original.jsonl'))}
E={r['id']:r for r in map(json.loads,open(work+'/gen_9_edited.jsonl'))}
df=pd.DataFrame([{'id':i,'view':O[i]['view'],'lang':O[i]['language'],'family':O[i]['family'],'ofail':O[i]['failure'],'efail':E[i]['failure'],'fix':E[i]['correct'] and not O[i]['correct'],'break':O[i]['correct'] and not E[i]['correct']} for i in O])
print('transitions');print(df[df.fix|df.break].groupby(['ofail','efail'],dropna=False).size().to_string())
print('\nby family');print(df.groupby('family')[['fix','break']].sum().to_string())
print('\nby language');print(df.groupby('lang')[['fix','break']].sum().to_string())
# disjoint fresh rows from same held-out groups; cap 128 balanced round robin
prac=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
used=set(O)
conf_groups=set(json.load(open(work+'/split_groups.json'))['confirm'])
core=['base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion']
cands=[r for r in prac if r['group_id'] in conf_groups and r['id'] not in used and r['view'] in core]
# oversample boundary (main mechanism) but retain all views: 64 boundary +64 distributed others
boundary=sorted([r for r in cands if r['view']=='boundary'],key=lambda r:r['id'])[:64]
others=sorted([r for r in cands if r['view']!='boundary'],key=lambda r:r['id'])
# balanced nonboundary views/languages
cells=collections.defaultdict(list)
for r in others:cells[(r['view'],r['language'])].append(r)
sel=[];p=0
while len(sel)<64:
    added=False
    for v in core:
        if v=='boundary':continue
        for lang in ['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']:
            c=cells[(v,lang)]
            if p<len(c) and len(sel)<64:sel.append(c[p]);added=True
    if not added:break
    p+=1
final=boundary+sel
json.dump([r['id'] for r in final],open(work+'/panel_final128.json','w'))
print('\nfinal',len(final),collections.Counter(r['view'] for r in final),collections.Counter(r['language'] for r in final))
# update notes with confirmed result
with open(work+'/notes.md','a') as f:f.write('''\n## Confirmation pass9, rank8 consensus at strength 3\n256 never-generated rows from 24 untouched group_ids: original 24/256=9.38%, edited 47/256=18.36%; paired +8.98pp, SE2.44, 32 wrong->right vs9 right->wrong. Boundary 15.4->50.0%, wrong_facts29->16, wrong_status16->6, wrong_answer177->168. Cuts 7->16. This is the current best.\n''')
```