```python
# Before the final pass, test whether the harmful 3x behavior is explained by schema-order disruption and whether low-dose changes are truly benign.
# Also identify a small set of transfer rows with non-trivial original accuracy for a dense final check.
trids=json.load(open(WORK+'/transfer256_ids.json'))
print('transfer composition',collections.Counter((r['family'],r['view']) for r in map(byid.get,trids)).most_common(12))
print('transfer ids',len(trids),'groups',len(set(byid[i]['group_id'] for i in trids)))
# Right answers lost by x3: concise gold/pred comparisons
lost=[i for i in ho if ho[i]['correct'] and not he[i]['correct']]
for i in lost[:4]:
    print('\n',ho[i]['family'],ho[i]['language'],ho[i]['view'],he[i]['failure'])
    print('gold',byid[i]['gold_response'][:180]); print('orig',ho[i]['response'].replace('\n',' ')[:180]);print('edit',he[i]['response'].replace('\n',' ')[:180])
# Current candidate 4 at alpha1 gave +1/128 without schema regressions, but x3 evidence shows dose extrapolation is unsafe.
# Candidate 2 alpha1 had 1-for-1 on dev512, cuts halved; candidate3 alpha1 +1/128. Preserve all metadata for final decision.
print('\nAll held-out x3 edits relative Fro range',min(v['relative_fro'] for v in meta4x3.values()),max(v['relative_fro'] for v in meta4x3.values()))
with open(WORK+'/notes.md','a') as f:
    f.write('\nHOLD512 candidate4 x3: original90/512=17.58%, edited63/512=12.30%; diff -5.27pp SE1.06, 2 WR /29 RW. 25/29 regressions wrong_schema. Strong reject; dev dose response did not replicate. Low-dose final candidate under consideration.\n')
```