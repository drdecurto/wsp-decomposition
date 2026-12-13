```python
# Re-evaluate the null sweep with correct bare-null detection and inspect exact changed failing responses.
for s in ['-1','0.5','1','2','4']:
    rr=readgen(f'gen_8_s{s}.jsonl'); oo=readgen('gen_8_original.jsonl')
    print(s,'bare null',sum(bool(re.search(r':\s*null\b',r['response'])) for r in rr),'quoted ?',sum(bool(re.search(r':\s*"\?"',r['response'])) for r in rr),'correct',sum(r['correct'] for r in rr))
# paired by id (files may order same but use map)
om={r['id']:r for r in readgen('gen_8_original.jsonl')}
changes=[]
for r in readgen('gen_8_s1.jsonl'):
    o=om[r['id']]
    if o['response']!=r['response']:
        changes.append((o,r))
print('changes',len(changes))
for o,r in changes[:8]:
    print('\nID',o['id'],'view',o['view'],'fails',o['failure'],'->',r['failure'])
    # longest common diff excerpts
    sm=difflib.SequenceMatcher(None,o['response'],r['response'])
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal': print(tag,repr(o['response'][max(0,i1-50):min(len(o['response']),i2+60)]),'=>',repr(r['response'][max(0,j1-50):min(len(r['response']),j2+60)]))
```