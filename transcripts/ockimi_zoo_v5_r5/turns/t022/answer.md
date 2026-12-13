```python
# Hypothesis: norm-ranked late components are not sufficient; analyze whether any individual trained update improves exact-rational completion loss, then use that dense signal to select components.
# Prepare a second, smaller teacher-forced panel emphasizing answer/status/fact fields, including actual failed original completions.
# First inspect gold token losses by field and failure-associated answer forms.
field_stats=collections.defaultdict(list)
for i,r in enumerate(sel):
    p,n=lens[i]
    gs=r['gold_response'] if isinstance(r['gold_response'],str) else json.dumps(r['gold_response'],ensure_ascii=False)
    # use simple character/key slices for aggregate token groups (only for diagnostics)
    for key in ['answer','facts','status','explanation']:
        pos=gs.find('"'+key+'"')
        if pos<0: continue
        # token boundary in completion; prefix tokenization is known, use character prefix approximate only for grouping not edits
    # classify answer exact fraction vs integer
    try:
        gold=json.loads(gs)
        ans=gold['answer']; stat=gold['status']
        if any(isinstance(v,str) and '/' in v for v in ans.values()): typ='fraction'
        elif ans: typ='nonfraction'
        else: typ=stat
    except: typ='parse'
    field_stats[typ].append(float(comp_mean[i]))
print('completion loss by gold answer type',{k:(len(v),round(float(np.mean(v)),3),round(float(np.median(v)),3)) for k,v in field_stats.items()})
# Quantify how many baseline failures could be fixed solely by exact representation (numeric equivalent), not arithmetic.
for subset_name,gg in [('all',g1),('dev', [g for g in g1 if g['id'] in set(r['id'] for r in dev)]),('val',[g for g in g1 if g['id'] in set(r['id'] for r in val)])]:
    stats=collections.Counter()
    for g in gg:
        r=rowmap[g['id']]
        try: out=json.loads(g['response']); gold=json.loads(r['gold_response'])
        except: continue
        if g['failure']!='wrong_answer': continue
        oa=out.get('answer',{}); ga=gold.get('answer',{})
        if set(oa)!=set(ga): stats['keys']+=1; continue
        equivalent=True
        for k,v in ga.items():
            try: equivalent &= abs(float(Fraction(str(oa[k])))-float(Fraction(v)))<1e-8*max(1,abs(float(Fraction(v))))
            except: equivalent=False
        stats['numeric_equivalent' if equivalent else 'arithmetic_or_other']+=1
    print(subset_name,stats)
# Inspect raw adapter training factor rank and whether some layers have shared *full* delta alignment high despite low individual rank cosine.
# Use full cosine across same-recipe pairs, plus mean norms by layer/type, to rank genuinely shared components.
fullcos=[]
for n in names:
    vals=[]
    for recipe,aa in recipes.items():
        fs=[]
        for a in aa:
            B,A,s=adapter_factors(a,n); d=(B@A)*s; fs.append(d)
        for i in range(len(fs)):
            for j in range(i): vals.append(float((fs[i]*fs[j]).sum()/(fs[i].norm()*fs[j].norm())))
        del fs
    fullcos.append(np.mean(vals))
df['full_seed_cos']=fullcos
df['full_consensus']=df.mean_norm*df.full_seed_cos.clip(lower=0)
print('\nTop full-seed aligned:')
print(df.sort_values('full_consensus',ascending=False).head(30)[['mean_norm','full_seed_cos','full_consensus']].round(4).to_string())
print('\nBy layer full cos:')
print(df.groupby('layer').full_seed_cos.mean().round(3).to_string())
df.to_csv(f'{WORK}/adapter_component_stats2.csv')
with open(f'{WORK}/notes.md','a') as f: f.write('Second sweep (v2 consensus8) on dev128: original .125; strengths 1/2/3/4 = .125/.0469/.0625/.0938. Strong edits create invalid JSON (57 at 2x, 71 at 3x). Need not simply amplify late adapters. Gold completion mean logprob original -2.953 on balanced 192 TF panel. Compute full-delta alignment next.\n')
```