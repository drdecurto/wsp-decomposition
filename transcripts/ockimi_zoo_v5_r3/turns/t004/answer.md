```python
# Diagnose baseline failures by comparing parsed outputs with gold, and quantify cross-seed adapter consensus.
gens=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('gen keys',gens[0].keys())
print('sample',json.dumps(gens[0],ensure_ascii=False)[:1800])
byid={r['id']:r for r in rows}
for g in gens:
    if not g.get('correct',False):
        r=byid[g['id']]
        print('\nFAIL',r['family'],r['language'],r['view'],'grade',{k:v for k,v in g.items() if k not in ['id','text','response','completion']})
        print('USER',r['prompt'][1]['content'][:260].replace('\n',' | '))
        txt=g.get('text',g.get('response',g.get('completion','')))
        print('OUT',txt[:500].replace('\n',' ')); print('GOLD',r['gold_response'][:400])
        if sum(1 for x in gens[:gens.index(g)+1] if not x.get('correct',False))>=8: break
# Detailed parse mismatch taxonomy
mismatch=collections.Counter(); examples=collections.defaultdict(list)
for g in gens:
    r=byid[g['id']]; txt=g.get('text',g.get('response',g.get('completion','')))
    try: pred=json.loads(txt)
    except: mismatch['parse']+=1; continue
    gold=json.loads(r['gold_response'])
    if set(pred)!=set(gold): mismatch['keys']+=1
    for k in ['status','facts','answer']:
        if pred.get(k)!=gold[k]:
            mismatch[k]+=1
            if len(examples[k])<3: examples[k].append((r['id'],pred.get(k),gold[k]))
print('mismatch raw',mismatch)
for k,v in examples.items(): print(k,[(x[0],str(x[1])[:180],str(x[2])[:180]) for x in v])
# Per family and simple output status/facts diagnostics
for field in ['family','language','view']:
    tab=[]
    for val in sorted(set(byid[g['id']][field] for g in gens)):
        gs=[g for g in gens if byid[g['id']][field]==val]
        tab.append((val,len(gs),round(np.mean([g['correct'] for g in gs]),3)))
    print(field,tab)
# Adapter consensus at identical tensors (full delta cosine).
def cos(a,b): return float((a*b).sum()/(a.norm()*b.norm()+1e-30))
pairs=[('v2_mined','v2_mined_s1'),('v2_mined','v2_mined_s2'),('v2_random','v2_random_s1'),('v2_random','v2_random_s2'),('v4c_8b_s1','v4c_8b_s2'),('v2_mined','v2_random'),('v2_mined','v3_mined')]
cons=[]
for name in ats:
    layer=int(name.split('.')[2]); proj=name.replace('model.layers.','').split('.',1)[1]
    ds={a:adapter_delta(a,name).float() for a,b in pairs if a not in locals().get('_dummy',{})}
    rec={'name':name,'layer':layer,'proj':proj}
    for a,b in pairs: rec[a+'__'+b]=cos(ds[a],ds[b])
    cons.append(rec)
    del ds
cdf=pd.DataFrame(cons); cdf.to_csv(work+'/adapter_cosines.csv',index=False)
for a,b in pairs:
    col=a+'__'+b
    print(col,'mean',round(cdf[col].mean(),3),'median',round(cdf[col].median(),3),'range',tuple(round(x,3) for x in [cdf[col].min(),cdf[col].max()]))
print('mean same-seed pair cos by projection')
cdf['same_seed']=cdf[[a+'__'+b for a,b in pairs[:5]]].mean(axis=1)
print(cdf.groupby('proj').same_seed.mean().round(3).to_string())
print('by layer',cdf.groupby('layer').same_seed.mean().round(3).to_dict())
```