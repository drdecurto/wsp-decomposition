```python
# A3 gives a significant +5.47pp on 512 fresh rows; use the final pass to compare conservative and amplified doses on transfer families.
tr_path=Path('$WSP_ROOT/wsp/practice_v2/practice.jsonl')
transfer=[]
with tr_path.open() as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='transfer_check': transfer.append(r)
print('transfer',len(transfer),'families',Counter(r['family'] for r in transfer),'groups',len(set(r['group_id'] for r in transfer)))
# Deterministic balanced 128: family x view round-robin, language diversity from shuffling within strata.
strata=defaultdict(list); rng=random.Random(14099)
for r in transfer: strata[(r['family'],r['view'])].append(r)
for v in strata.values(): rng.shuffle(v)
sel=[]; keys=sorted(strata)
while len(sel)<128 and any(strata.values()):
    for k in keys:
        if strata[k] and len(sel)<128: sel.append(strata[k].pop())
ids=[r['id'] for r in sel]
(work/'transfer128_ids.json').write_text(json.dumps(ids))
print('selected',Counter(r['family'] for r in sel),Counter(r['view'] for r in sel),Counter(r['language'] for r in sel))
# Final-pass baseline is A3; sweep multipliers correspond to effective A strengths 1,2,3,4.
# Keep strengths within allowed nonzero [-4,4].
print('saved A3; sweep [.3333333,.6666667,1,1.3333333] = effective A[1,2,3,4]')
# Analyze validation transitions for later notes, especially gains by status and family.
ro={r['id']:r for r in map(json.loads,(work/'gen_9_original.jsonl').open())}
re={r['id']:r for r in map(json.loads,(work/'gen_9_edited.jsonl').open())}
print('by family orig/edit')
for fam in sorted(set(r['family'] for r in ro.values())):
    ids2=[i for i,r in ro.items() if r['family']==fam]
    print(fam,len(ids2),sum(ro[i]['correct'] for i in ids2),sum(re[i]['correct'] for i in ids2))
print('failure transitions',Counter((ro[i]['failure'],re[i]['failure']) for i in ro if ro[i]['correct']!=re[i]['correct']))
with (work/'notes.md').open('a') as f:
    f.write('\nPass9 A3 valid512 (row-disjoint): original .152344, A3 .207031, paired +.054688 SE .0133; +38/-10. wrong_answer 356->343, wrong_facts 36->30, wrong_status 38->23. Boundary .161->.468. zh-cn .139->.333, zh-tw .068->.318; en .282->.154 regression. Strong keep. Final pass transfer128 A effective 1/2/3/4 via multipliers 1/3,2/3,1,4/3.\n')
```