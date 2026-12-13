```python
# Test the null-gate hypothesis against paired outcomes: which failures change, and does amplification produce a dose-response?
def paired(basefn, otherfn):
    aa=readgen(basefn); bb=readgen(otherfn); bm={r['id']:r for r in aa}
    trans=collections.Counter((bm[r['id']]['failure'],r['failure']) for r in bb)
    return sum((not bm[r['id']]['correct']) and r['correct'] for r in bb),sum(bm[r['id']]['correct'] and (not r['correct']) for r in bb),trans
for s in ['-1','0.5','1','2','4']:
    rr=readgen(f'gen_8_s{s}.jsonl'); wr,rl,tr=paired('gen_8_original.jsonl',f'gen_8_s{s}.jsonl')
    print('\nstrength',s,'correct',sum(r['correct'] for r in rr),'fails',collections.Counter(r['failure'] for r in rr),'wrong->right',wr,'right->wrong',rl)
    print('transitions',tr.most_common(12))
    print('null responses',sum('"null"' in r['response'] for r in rr),'question facts',sum(': "?"' in r['response'] for r in rr))
print('\nFWD directories')
for d in ['fwd_2','fwd_3','fwd_7']:
    print(d,os.listdir(d)); print(open(d+'/meta.json').read()[:1000])
```