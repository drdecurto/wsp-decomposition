```python
# Quantify paired gains/losses and identify the examples and failure categories driving E3's apparent gain.
def paired(fo,fe):
    o={x['id']:x for x in readj(fo)}; e={x['id']:x for x in readj(fe)}
    ids=list(o); wr=sum((not o[i]['correct']) and e[i]['correct'] for i in ids); rw=sum(o[i]['correct'] and (not e[i]['correct']) for i in ids)
    return wr,rw,collections.Counter((o[i]['failure'],e[i]['failure']) for i in ids if o[i]['correct']!=e[i]['correct'])
for k in range(3,8):
    strengths=sorted([os.path.basename(f)[len(f'gen_{k}_s'):-6] for f in glob.glob(f'gen_{k}_s*.jsonl')],key=float)
    for s in strengths:
        wr,rw,tr=paired(f'gen_{k}_original.jsonl',f'gen_{k}_s{s}.jsonl')
        print(k,s,'wrong->right',wr,'right->wrong',rw,'net',wr-rw,'transitions',tr.most_common(8))
# E3 transitions by family/view/language
orig={x['id']:x for x in readj('gen_3_original.jsonl')}; ed={x['id']:x for x in readj('gen_3_s4.jsonl')}
for direction in [False,True]:
    ch=[ed[i] for i in orig if ed[i]['correct'] and not orig[i]['correct']] if not direction else [orig[i] for i in orig if orig[i]['correct'] and not ed[i]['correct']]
    print('gains' if not direction else 'losses',len(ch),'family',collections.Counter(x['family'] for x in ch),'view',collections.Counter(x['view'] for x in ch),'lang',collections.Counter(x['language'] for x in ch))
    for x in ch[:5]: print(x['id'],x['family'],x['view'],x['language'],x['failure'])
```