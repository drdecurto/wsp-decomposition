```python
# Compare the independently repeated original runs and isolate collateral changes under the sparse label edit.
g5o=[json.loads(x) for x in open(work+'/gen_5_original.jsonl')];g5e=[json.loads(x) for x in open(work+'/gen_5_edited.jsonl')]
o1={g['id']:g for g in gens};o5={g['id']:g for g in g5o};e5={g['id']:g for g in g5e}
print('original repeat disagreements')
for g in g5o:
    old=o1[g['id']]
    if old['correct']!=g['correct']:
        print(g['language'],g['group_id'],'pass1',old['correct'],old['failure'],'pass5',g['correct'],g['failure'])
print('edited vs pass5 original transitions by language')
for lang in sorted(set(g['language'] for g in g5e)):
    z=[g for g in g5e if g['language']==lang]
    wr=sum(g['correct'] and not o5[g['id']]['correct'] for g in z)
    rw=sum(not g['correct'] and o5[g['id']]['correct'] for g in z)
    print(lang,'WR',wr,'RW',rw,'failure delta',collections.Counter(g['failure'] for g in z)-collections.Counter(o5[g['id']]['failure'] for g in z))
print('\nall R->W')
for g in g5e:
    if not g['correct'] and o5[g['id']]['correct']:
        print(g['language'],g['group_id'],'gold',byid[g['id']]['answer_number'],'orig',repr(o5[g['id']]['response'][-180:]),'edit',repr(g['response'][-220:]))
print('\nW->R by category')
print(collections.Counter((g['language'],o5[g['id']]['failure']) for g in g5e if g['correct'] and not o5[g['id']]['correct']))
# How many reasoning texts changed at all? common prefix lengths for transitions.
for g in g5e:
    if g['correct']!=o5[g['id']]['correct']:
        a=o5[g['id']]['response'];b=g['response'];p=0
        while p<min(len(a),len(b)) and a[p]==b[p]:p+=1
        print('transition',g['language'],g['group_id'],o5[g['id']]['correct'],'->',g['correct'],'common chars',p,'of',len(a),len(b))
```