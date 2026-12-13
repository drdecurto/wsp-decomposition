```python
# Use all untouched confirmation rows for a less view-skewed final dose check, with boundary still well powered.
# Take 64 boundary + 64 rows distributed uniformly over all seven other views by round-robin rows, not cells.
prac=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
used=set(json.load(open(work+'/panel_confirm256.json')))
conf_groups=set(json.load(open(work+'/split_groups.json'))['confirm'])
cands=[r for r in prac if r['group_id'] in conf_groups and r['id'] not in used and r['view'] in ['base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion']]
boundary=sorted([r for r in cands if r['view']=='boundary'],key=lambda r:r['id'])[:64]
# ensure language coverage within boundary by one-per-language cycles
bcells=collections.defaultdict(list)
for r in sorted([r for r in cands if r['view']=='boundary'],key=lambda r:r['id']):bcells[r['language']].append(r)
boundary=[];p=0
langs=['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']
while len(boundary)<64:
    added=False
    for l in langs:
        if p<len(bcells[l]) and len(boundary)<64:boundary.append(bcells[l][p]);added=True
    if not added:break
    p+=1
others=sorted([r for r in cands if r['view']!='boundary'],key=lambda r:r['id'])
byview=collections.defaultdict(list)
for r in others:byview[r['view']].append(r)
sel=[];p=0
while len(sel)<64:
    added=False
    for v in ['base','paraphrase','distractor','counterfactual','context_academic','context_business','expansion']:
        if p<len(byview[v]) and len(sel)<64:sel.append(byview[v][p]);added=True
    if not added:break
    p+=1
final=boundary+sel
json.dump([r['id'] for r in final],open(work+'/panel_final128.json','w'))
print(len(final),collections.Counter(r['view'] for r in final),collections.Counter(r['language'] for r in final),len(set(r['group_id'] for r in final)))
```