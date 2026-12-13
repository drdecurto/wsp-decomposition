```python
# Check whether the trained adapters actually encode exact-rational behavior, and select a maximal late-layer packet.
# Compare common directions across recipes; cross-recipe agreement indicates task-general vs seed noise.
for a,b in [('v2_mined','v4c_8b_s1'),('v2_random','v4c_8b_s1'),('v3_mined','v4c_8b_s1'),('v2_mined','v2_no_counterfactual'),('v2_mined','v2_translated'),('v3_mined','v3_random')]:
    vals=[]
    for name in ats:
        vals.append(inn(a,name,b,name)/math.sqrt(inn(a,name,a,name)*inn(b,name,b,name)+1e-30))
    print(a,b,'mean',round(np.mean(vals),3),'median',round(np.median(vals),3),'late35',round(vals[-1],3))
# Inspect the actual failures after attention intervention for whether any behavior changed.
g5=[json.loads(x) for x in open(work+'/gen_5_s3.jsonl')]
g5o=[json.loads(x) for x in open(work+'/gen_5_original.jsonl')]
print('changed texts at strength3',sum(a['response']!=b['response'] for a,b in zip(g5,g5o)))
for a,b in zip(g5o,g5):
    if a['response']!=b['response']:
        print('CHANGE',a['id'],a['failure'],b['failure'],'ORIG',a['response'][:180].replace('\n',' '),'NEW',b['response'][:180].replace('\n',' '))
        if sum(1 for x,y in zip(g5o[:g5o.index(a)+1],g5[:g5o.index(a)+1]) if x['response']!=y['response'])>=3:break
# Candidate 4: one comprehensive layer-35 block plus another high-consensus late MLP down projection.
for n in edited():drop_edit(n)
chosen=[f'model.layers.35.{p}' for p in ['mlp.gate_proj.weight','mlp.up_proj.weight','mlp.down_proj.weight','self_attn.q_proj.weight','self_attn.k_proj.weight','self_attn.v_proj.weight','self_attn.o_proj.weight']]
chosen+=['model.layers.31.mlp.down_proj.weight']
info=[]
for name in chosen:
    orig=load_original(name).float(); delta=sum(adapter_delta(a,name).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
    save_edit(name,orig+delta);info.append((name,float(delta.norm()/orig.norm())))
print('candidate4',info)
with open(work+'/notes.md','a') as f:
    f.write('\nCandidate3 v/o 32-35 sweep dev128 strengths1/2/3 all 10.94%, 0 wrong->right and 0 right->wrong. Late attention alone also insufficient.\n')
    f.write('Candidate4: complete layer35 q/k/v/o + gate/up/down plus layer31 down; tests whether complete local circuit is needed.\n')
```