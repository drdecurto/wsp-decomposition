```python
# Summarize actual failure semantics and rank adapter changes by cross-seed consistency, without materializing full model deltas.
for g in gen:
    if not g['correct'] and g['failure']=='wrong_answer':
        r=rbyid[g['id']]
        print('\n',r['family'],r['language'],r['view'],'USER:',r['prompt'][1]['content'].split('\nJSON answer')[0][:180])
        print('GOLD:',r['gold_response'][:230])
        print('OUT :',g['response'][:400].replace('\n',' '))
        if sum(1 for x in gen[:gen.index(g)+1] if not x['correct'] and x['failure']=='wrong_answer')>=5: break
print('\nFailure by family',collections.Counter((rbyid[g['id']]['family'],g['failure']) for g in gen if not g['correct']))
# Parse predicted/gold answers to identify exact rational vs decimal and copying patterns.
def pjson(s):
    try:return json.loads(s)
    except:return None
ctr=collections.Counter()
for g in gen:
    p=pjson(g['response']); gold=json.loads(rbyid[g['id']]['gold_response'])
    if p and g['failure']=='wrong_answer':
        pa=p.get('answer'); ga=gold.get('answer')
        if isinstance(pa,dict) and isinstance(ga,dict):
            for k in ga:
                sv=str(pa.get(k)); gv=str(ga.get(k))
                ctr[('pred_missing' if k not in pa else 'decimal' if '.' in sv else 'integer' if sv.lstrip('-').isdigit() else 'fraction' if '/' in sv else 'other', 'gold_integer' if gv.lstrip('-').isdigit() else 'gold_fraction')]+=1
print('wrong answer format categories',ctr)
# Compact LoRA factor geometry.
fac_cache={}
def fac(a,n):
    key=(a,n)
    if key not in fac_cache:
        B,A,s=adapter_factors(a,n)
        fac_cache[key]=(B.float(),A.float(),float(s))
    return fac_cache[key]
def dnorm2(a,n):
    B,A,s=fac(a,n)
    return float(s*s*torch.trace((B.T@B)@(A@A.T)))
def dcos(a,b,n):
    B1,A1,s1=fac(a,n); B2,A2,s2=fac(b,n)
    inner=s1*s2*torch.trace((B1.T@B2)@(A2@A1.T))
    return float(inner)/math.sqrt(dnorm2(a,n)*dnorm2(b,n))
# Names grouped by projection type, excluding k/v which are smaller.
projnames=[n for n in ats if any(x in n for x in ['q_proj','o_proj','gate_proj','up_proj','down_proj'])]
reps=['v2_mined','v2_mined_s1','v2_mined_s2']
records=[]
for n in projnames:
    lay=int(n.split('.')[2]); typ=n.split('.')[-2]
    ns=[math.sqrt(dnorm2(a,n)) for a in reps]
    cs=[dcos(reps[i],reps[j],n) for i,j in [(0,1),(0,2),(1,2)]]
    w=load_original(n)
    records.append(dict(name=n,layer=lay,type=typ,norm=np.mean(ns),rel=np.mean(ns)/float(w.norm()),cos=np.mean(cs)))
df=pd.DataFrame(records)
print('\nTop consensus * relative norm:')
print(df.assign(score=df.rel*df.cos).sort_values('score',ascending=False).head(25).to_string(index=False))
print('\nMean by type',df.groupby('type')[['norm','rel','cos']].mean())
print('\nMean relative norm by layer/type (q,o,gate,up,down):')
print(df.pivot(index='layer',columns='type',values='rel').round(4).to_string())
df.to_csv('adapter_geometry.csv',index=False)
```