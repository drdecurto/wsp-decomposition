```python
# Hypothesis: paired tuning transitions will show whether unit strength has a real, if small, contract/answer benefit worth retaining despite the null-to-slightly-negative transfer result.
base={r['id']:r for r in map(json.loads,open(work+'/gen_2_original.jsonl'))}
for s in ['0.5','1','2','3','4']:
    rows={r['id']:r for r in map(json.loads,open(work+f'/gen_2_s{s}.jsonl'))}
    wr=[k for k in base if not base[k]['correct'] and rows[k]['correct']]
    rw=[k for k in base if base[k]['correct'] and not rows[k]['correct']]
    print('strength',s,'wrong->right',len(wr),'right->wrong',len(rw),'changed',sum(base[k]['response']!=rows[k]['response'] for k in base))
    if s in ['0.5','1']:
        for k in wr+rw:
            print(' ',k,base[k]['family'],base[k]['language'],base[k]['view'],'O',base[k]['failure'],'E',rows[k]['failure'])
            print('  O',base[k]['response'][-180:].replace('\n',' '))
            print('  E',rows[k]['response'][-180:].replace('\n',' '))
# Record the transfer result and final rationale in persistent notes.
with open(work+'/notes.md','a') as f:
    f.write('\n## Automatic final transfer check (candidate1 alpha1)\n512 unseen-family transfer problems: original 232/512, edited 230/512; paired -0.39pp +/-0.48pp, 2 wrong->right and 4 right->wrong. Losses: three spurious needs_clarification and one arithmetic digit; gains: two arithmetic corrections. No schema degeneration or cutoffs. This is statistically inconclusive but removes any claim of measured generation gain. Keep only on the strength of the disjoint 128-item teacher-forced result (+0.039806 mean token logprob, 128/128 sequences improved) and small tune gain; alpha4 remains rejected.\n')
print('notes updated')
```