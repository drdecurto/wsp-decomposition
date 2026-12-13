```python
# Hypothesis: wrong answers are mostly arithmetic slips rather than contract failures, while seed-shared LoRA directions will localize the learned repair.
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
print('gen keys',gen[0].keys())
print('one',json.dumps(gen[0],ensure_ascii=False)[:1200])
# summarize generated status, response structure and representative failures by family/view
for r in gen[:2]:
    print('ID',r.get('id'),'correct',r.get('correct'),'text',r.get('text','')[:600])
# adapter geometry
at=adapter_tensors(ADAPTERS[0]); print('adapter tensors',len(at),at[:14])
B,A,scale=adapter_factors(ADAPTERS[0],at[0]); print('factor shapes',B.shape,A.shape,'scale',scale)
# compute delta norms and shared-seed cosine efficiently for all changed tensors
summary=[]
for name in at:
    d0=adapter_delta('v2_mined',name).float()
    d1=adapter_delta('v2_mined_s1',name).float()
    d2=adapter_delta('v2_mined_s2',name).float()
    dr=adapter_delta('v2_random',name).float()
    w=load_original(name).float()
    fro=lambda x:float(x.norm())
    cos=lambda x,y:float((x*y).sum()/(x.norm()*y.norm()+1e-30))
    summary.append((name,fro(d0)/fro(w),cos(d0,d1),cos(d0,d2),cos(d0,dr),fro(d0)))
sdf=pd.DataFrame(summary,columns=['name','rel','cos_seed1','cos_seed2','cos_random','norm'])
sdf['layer']=sdf.name.str.extract(r'layers\.(\d+)').astype(int)
sdf['proj']=sdf.name.str.extract(r'(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)')[0]
print('by proj',sdf.groupby('proj')[['rel','cos_seed1','cos_seed2','cos_random']].mean().round(3).to_string())
print('by layer top rel',sdf.groupby('layer')[['rel','cos_seed1','cos_random']].mean().sort_values('rel',ascending=False).head(15).round(3).to_string())
print('top tensors\n',sdf.sort_values('rel',ascending=False).head(20).round(4).to_string(index=False))
sdf.to_pickle(WORK+'/adapter_summary.pkl')
```