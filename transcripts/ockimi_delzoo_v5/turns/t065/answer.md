```python
# Hypothesis: response transitions and teacher-forced metadata can isolate a sparse pro-decimal neuron set whose deletion (not amplification) increases unevaluated exact fractions without damaging JSON.
from collections import Counter,defaultdict
# Transition summaries for E
for s in ['-1','0.5','1','2','4']:
    a={r['id']:r for r in map(json.loads,open(work+'/gen_7_original.jsonl'))}
    b={r['id']:r for r in map(json.loads,open(work+f'/gen_7_s{s}.jsonl'))}
    def typ(r):
        try:
            o=json.loads(r['response']); ans=o.get('answer',{})
            vals=list(ans.values()) if isinstance(ans,dict) else []
            if not vals: return 'empty'
            v=str(vals[0])
            return 'fraction' if '/' in v else ('decimal' if '.' in v else 'integer')
        except: return 'invalid'
    tab=Counter((typ(a[i]),typ(b[i])) for i in a)
    print('E',s,'types',tab.most_common(12))
    print('family correctness', {fam:(sum(a[i]['correct'] for i in a if a[i]['family']==fam),sum(b[i]['correct'] for i in b if b[i]['family']==fam),sum(a[i]['family']==fam for i in a)) for fam in set(r['family'] for r in a.values())})
print('\nTF item structures')
for fn in ['tf_format_items.json','tf_actual_gold_items.json','tf_controlled_items.json','tfval_items.json']:
    x=json.load(open(work+'/'+fn)); print(fn,len(x),str(x[:2])[:1800])
print('\nFWD META')
for d in sorted(glob.glob(work+'/fwd_*')):
    meta=json.load(open(d+'/meta.json')); print(os.path.basename(d),meta.get('n_texts'),meta.get('n_tokens'),meta.get('pool'))
print('tok dot/slash',[(s,tok.encode(s).ids) for s in ['/','.', ' / ', ' . ','/36','.388']])
```