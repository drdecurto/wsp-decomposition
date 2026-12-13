```python
# Compare the two candidate dose-responses on their actual problem sets and inspect paired teacher-forced scores.
def loadgen(p): return [json.loads(x) for x in open(p)]
def tab(rs,key):
    z=collections.defaultdict(lambda:[0,0])
    for r in rs: z[r[key]][0]+=int(r['correct']); z[r[key]][1]+=1
    return {k:f'{a}/{b}' for k,(a,b) in z.items()}
for k in [1,2,3,6,7]:
    ps=glob.glob(f'gen_{k}*.jsonl'); rs=loadgen([p for p in ps if 'original' in p][0]) if any('original' in p for p in ps) else loadgen(f'gen_{k}.jsonl')
    print('\nGEN',k,'n',len(rs),'groups',len(set(r['group_id'] for r in rs)),'family',tab(rs,'family'))
    print('views',tab(rs,'view'))
    print('failure',collections.Counter(r['failure'] for r in rs))
for p in ['gen_6_s2.jsonl','gen_7_s2.jsonl']:
    rs=loadgen(p); print('\n',p,'failure',collections.Counter(r['failure'] for r in rs)); print('views',tab(rs,'view')); print('families',tab(rs,'family'))
a={r['id'] for r in loadgen('gen_6_original.jsonl')}; b={r['id'] for r in loadgen('gen_7_original.jsonl')}
print('id overlap 6/7',len(a&b))
# original->edited transitions for best strengths
for orig,new in [('gen_6_original.jsonl','gen_6_s2.jsonl'),('gen_7_original.jsonl','gen_7_s2.jsonl')]:
    o={r['id']:r for r in loadgen(orig)}; n={r['id']:r for r in loadgen(new)}
    transitions=collections.Counter((o[i]['correct'],n[i]['correct']) for i in o)
    print(new,transitions)
    for i in o:
        if o[i]['correct']!=n[i]['correct']:
            print(' ',i,o[i]['language'],o[i]['view'],o[i]['failure'],'->',n[i]['failure'])
# TF paired log probs: aggregate only positions belonging to each text, total/mean and gold-vs-generated preference.
lps=[]
for d in ['fwd_4','fwd_5']:
    lp=np.load(d+'/token_logprobs.npy'); nt=json.load(open(d+'/meta.json'))['n_tokens']; lps.append(lp)
    vals=[]
    for i,n in enumerate(nt): vals.append(np.nanmean(lp[i,:max(0,n-1)]))
    vals=np.array(vals)
    print(d,'mean token lp',np.nanmean(vals),'gold',np.nanmean(vals[::2]),'gen',np.nanmean(vals[1::2]),'gold-gen',np.nanmean(vals[::2]-vals[1::2]))
if len(lps)==2:
    scores=[]
    for lp in lps:
        scores.append(np.array([np.nanmean(lp[i,:max(0,json.load(open(d+'/meta.json'))['n_tokens'][i]-1))]) for i in range(lp.shape[0])]))
print('existing variables recipe',recipe if 'recipe' in globals() else None)
```