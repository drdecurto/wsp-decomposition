```python
# Check exact near-miss structure after replacing only the placeholder token, rather than requiring exact explanation text.
for label,R in [('diag',B),('null8',list(base8.values()))]:
    cats=Counter(); near=[]
    for r in R:
        try:o=json.loads(r['response']);g=json.loads(P[r['id']]['gold_response'])
        except:continue
        if not isinstance(o.get('facts'),dict):continue
        miss=[k for k,v in o['facts'].items() if isinstance(v,str) and '?' in v and g.get('facts',{}).get(k) is None]
        if miss:
            oo=deepcopy(o) if 'deepcopy' in globals() else json.loads(json.dumps(o))
            for k in miss:oo['facts'][k]=None
            keysame=set(o)==set(g) and set(o['facts'])==set(g['facts']) and set(o.get('answer',{}))==set(g.get('answer',{}))
            status=o.get('status')==g.get('status'); ans=semeq(o.get('answer'),g.get('answer')); facts=semeq(oo.get('facts'),g.get('facts'))
            cats[(status,ans,facts,keysame)]+=1
            if status and ans and facts and keysame:near.append(r)
    print(label,cats,'near excluding explanation',len(near),'examples',[(r['id'],r['family'],r['language']) for r in near[:10]])
# inspect gold response and all same-id near candidates to see if explanation is indeed the only difference
r=next(r for r in B if r['id']=='c53492db1b3e9d7838f8a5e0')
o=json.loads(r['response']);g=json.loads(P[r['id']]['gold_response']);o['facts']['distance_km']=None
print('near same excluding expl',all(semeq(o[k],g[k]) for k in ['status','answer','facts']),o,g)
# Compute down_proj causal vector and relative size needed to flip actual top competitor at L36 with fixed final-state approximation.
name='model.layers.32.mlp.down_proj.weight'; W=load_original(name).float(); v=W[:,9840].clone()
print('v norm',v.norm().item(),'D32 equal?',torch.equal(v,D32),'D32-v',float((D32-v).norm()))
for i,q in [(0,238),(3,293)]:
    h36=torch.tensor(H36_7[i,q]).float(); hn=nf*h36/(h36.norm()/np.sqrt(4096)); lg=Uo@hn
    top=int(lg.argmax()); dlog=float(lg[845]-lg[top])
    # add residual c*v at L32; approximation uses same final norm as observed and downstream final hidden delta.
    print('actual site',i,q,'top',repr(tok.decode([top])),top,'margin',dlog)
    for c in [0.25,0.5,1,2,3,4,6,8,12]:
        l2=Uo@(hn+nf*(c*A7[i,q,9840]*v)/(h36.norm()/np.sqrt(4096)))
        print(c,'new margin',round(float(l2[845]-l2[top]),2),'newtop',repr(tok.decode([int(l2.argmax())])))
```