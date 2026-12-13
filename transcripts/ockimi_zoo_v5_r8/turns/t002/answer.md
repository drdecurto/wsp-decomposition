```python
# Hypothesis: a small set of late, high-consensus LoRA components carries most reproducible task adaptation; measure norms and cross-seed alignment before choosing an edit.
import math, itertools, time
pr=[r for r in rows if r['split']=='practice']
tc=[r for r in rows if r['split']=='transfer_check']
def gold(r):
    try:return json.loads(r['gold_response'])
    except:return {}
print('practice groups/families',len(set(r['group_id'] for r in pr)),collections.Counter(r['family'] for r in pr))
print('status by view')
for v in sorted(set(r['view'] for r in pr)):
    rr=[r for r in pr if r['view']==v]
    print(v,len(rr),collections.Counter(gold(r).get('status') for r in rr))
print('languages',collections.Counter(r['language'] for r in pr))
print('transfer status',collections.Counter(gold(r).get('status') for r in tc))
ats=adapter_tensors(ADAPTERS[0])
print('adapter tensors',len(ats),ats[:8])
# Cache factors one adapter at a time and original weight squared norms once.
wnorm={}
for n in ats:
    w=load_original(n); wnorm[n]=float((w.double()**2).sum()); del w
stats=[]; deltas_by_adapter={}
for ai,a in enumerate(ADAPTERS):
    dd={}
    for n in ats:
        B,A,s=adapter_factors(a,n)
        B=B.float(); A=A.float()
        # ||sBA||_F^2 without constructing the full matrix
        norm2=float(s*s)*float((A@A.T)*(B.T@B)).sum()
        dd[n]=(B,A,s,norm2)
        stats.append((a,n,math.sqrt(max(norm2,0)),math.sqrt(max(norm2,0)/wnorm[n])))
    deltas_by_adapter[a]=dd
    print('done',a)
st=pd.DataFrame(stats,columns=['adapter','name','norm','rel'])
st['layer']=st.name.str.extract(r'layers\.(\d+)').astype(int)
st['module']=st.name.str.extract(r'(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)')[0]
piv=st.groupby(['adapter'])[['norm','rel']].mean()
print('mean rel by adapter',piv.sort_values('rel',ascending=False).to_string())
agg=st.groupby(['layer','module']).agg(rel=('rel','mean'),norm=('norm','mean')).reset_index()
print('top components mean relative norm')
print(agg.sort_values('rel',ascending=False).head(40).to_string(index=False))
st.to_pickle(work+'/adapter_stats.pkl')
print('weight norm cache done',len(wnorm))
```