```python
# Analyze dose-response failures and build a clean 256-row untouched-group confirmation panel.
import json,glob,collections,os,math
import numpy as np,pandas as pd,torch
work='$WSP_ROOT/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
prac=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
pby={r['id']:r for r in prac}
sp=json.load(open(work+'/split_groups.json'))
confirm_groups=sp['confirm']
# All available confirmation rows, cap 256 stratified by group order while retaining language/view diversity.
conf_rows=[r for r in prac if r['group_id'] in set(confirm_groups)]
print('available confirm rows',len(conf_rows),'groups',len(set(r['group_id'] for r in conf_rows)))
# The original 512 panel used one subset; use up to 256 confirmation ids disjoint from dev128 and all earlier generated ids.
used=set()
for f in glob.glob(work+'/gen_*.jsonl'):
    try:
        for r in map(json.loads,open(f)): used.add(r['id'])
    except: pass
candidates=[r for r in conf_rows if r['id'] not in used]
print('never generated candidates',len(candidates))
# deterministic round-robin over view/language, shuffled within cells by stable id; choose 256 balanced across 8 views x 13 langs
core=['base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion']
candidates=[r for r in candidates if r['view'] in core]
cells=collections.defaultdict(list)
for r in sorted(candidates,key=lambda x:x['id']): cells[(r['view'],r['language'])].append(r)
selected=[]; ptr=0
while len(selected)<256:
    added=False
    for v in core:
        for lang in ['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']:
            c=cells[(v,lang)]
            if ptr<len(c) and len(selected)<256:
                selected.append(c[ptr]);added=True
    if not added: break
    ptr+=1
print('selected',len(selected),collections.Counter(r['view'] for r in selected),collections.Counter(r['language'] for r in selected))
json.dump([r['id'] for r in selected],open(work+'/panel_confirm256.json','w'))
# Inspect exact transitions for best dev dose a3 vs a4
G={}
for a in ['original','s2','s3','s4']:
    G[a]={r['id']:r for r in map(json.loads,open(work+f'/gen_8_{a}.jsonl'))}
for a in ['s2','s3','s4']:
    print(a,collections.Counter((G['original'][i]['failure'],G[a][i]['failure']) for i in G[a] if G['original'][i]['correct']!=G[a][i]['correct']))
print('boundary a3 fixes:')
for i,r in G['original'].items():
    if r['view']=='boundary' and G['s3'][i]['correct'] and not r['correct']:
        print(r['language'],r['family'],'orig',r['response'][:160].replace('\n',' '),'new',G['s3'][i]['response'][:160])
# save a3 as candidate best
for n in edited():
    orig=load_original(n); cur=load(n); save_edit(n,orig+3*(cur-orig))
print('a3 saved')
```