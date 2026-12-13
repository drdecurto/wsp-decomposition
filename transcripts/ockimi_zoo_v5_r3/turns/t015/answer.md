```python
# Prepare paired gold-versus-failing completions for token-level localization of the final-layer arithmetic/format circuit.
g3o=[json.loads(x) for x in open(work+'/gen_3_original.jsonl')]
g3e=[json.loads(x) for x in open(work+'/gen_3_edited.jsonl')]
print('candidate2 exact same response',sum(a['response']==b['response'] for a,b in zip(g3o,g3e)),'of',len(g3o))
print('changed among correct',sum(a['response']!=b['response'] for a,b in zip(g3o,g3e) if a['correct']))
# Pick answer-only failures, prioritizing decimal outputs and family/language diversity.
cands=[]
for g in g3o:
    if g['correct']:continue
    try:p=json.loads(g['response']); gold=json.loads(byid[g['id']]['gold_response'])
    except:continue
    if p.get('status')==gold['status'] and p.get('facts')==gold['facts'] and p.get('answer')!=gold['answer']:
        txt=str(p.get('answer'))
        score=3*('.' in txt)+len(g['response'])/10000
        cands.append((score,g))
cands.sort(key=lambda x:x[0],reverse=True)
selected=[]; seenfam=set(); seenlang=set()
# greedy diversity
for score,g in cands:
    if g['family'] not in seenfam or (len(selected)>=6 and g['language'] not in seenlang):
        selected.append(g);seenfam.add(g['family']);seenlang.add(g['language'])
        if len(selected)==8:break
if len(selected)<8:selected=cands[:8]
items=[]
for g in selected:
    r=byid[g['id']]
    items.append({'id':g['id'],'completion':g['response']})
    items.append({'id':g['id'],'completion':'gold'})
json.dump(items,open(work+'/tf_items16.json','w'),ensure_ascii=False)
json.dump([g['id'] for g in selected],open(work+'/tf_selected_ids.json','w'))
print('selected',[(g['id'],g['family'],g['language'],g['view'],g['response'][g['response'].find('"answer"'):g['response'].find('"answer"')+130].replace('\n',' ')) for g in selected])
with open(work+'/notes.md','a') as f:
    f.write('\nCandidate2 layers32-35 gate/up: paired panel512 exactly 0 net (1 wrong->right, 1 right->wrong), accuracy 13.87%. Late MLP-only updates insufficient.\n')
    f.write('Next TF: 8 failing original completions vs gold, token-level layer35 MLP activations and layers35/36 residual, to localize rational-vs-decimal output directions.\n')
print('items',len(items))
```