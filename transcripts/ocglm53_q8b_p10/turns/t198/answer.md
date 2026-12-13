```python
# FREE ANALYSIS: (1) which null form passes the grader (search gens); (2) per-family accuracy under variants; (3) '/'-fork texts
import json, collections, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
pat_unq=re.compile(r':\s*null\b'); pat_str=re.compile(r':\s*"null"')
for g in ['gen_1','gen_3','gen_4']:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    ne=[r for r in rs if r['expected_status']=='needs_clarification']
    c=collections.Counter()
    for r in ne:
        u=bool(pat_unq.search(r['response'])); s=bool(pat_str.search(r['response']))
        form='unquoted_null' if u else ('str_null' if s else 'other')
        c[(form, r['correct'] in (True,'True'))]+=1
    print(g,'needs rows',len(ne),dict(c))
# per-family accuracy under variants (gen_3: A-D; gen_4: A,E,H,F2), solved-expected only
def perfam(gen_file, meta_file):
    rs=[json.loads(l) for l in open(W+'/'+gen_file)]
    m=json.load(open(W+'/'+meta_file))
    occ=collections.defaultdict(int); key2v={}
    for x in m:
        k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
    occ2=collections.defaultdict(int); d=collections.defaultdict(lambda:[0,0])
    for r in rs:
        k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1
        if r['expected_status']!='solved': continue
        kk=(key2v[k],r['family']); d[kk][1]+=1
        if r['correct'] in (True,'True'): d[kk][0]+=1
    return {k:f'{v[0]}/{v[1]}' for k,v in sorted(d.items())}
print('\nper-family solved acc (variant):')
print('gen_3:',perfam('gen_3.jsonl','pv_meta.json'))
print('gen_4:',perfam('gen_4.jsonl','pv2b_meta.json'))
# '/'-fork texts from tf5
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
for tag in ['intans_done','num_done','after_den','expl_after_num']:
    idxs=[i for i,x in enumerate(tf5m) if x['tag']==tag][:3]
    print('\n',tag)
    for i in idxs: print('   tail:',repr(tf5t[i][-70:]))
```