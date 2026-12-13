```python
# Diagnose the dominant wrong-answer category and inspect compact failing examples, then quantify adapter deltas.
gen=[json.loads(x) for x in open('gen_1.jsonl')]
print('gen keys',gen[0].keys())
print('one record',json.dumps(gen[0],ensure_ascii=False)[:1600])
# join to practice
rbyid={r['id']:r for r in rows}
for g in gen[:0]: pass
# failure distribution and representative short excerpts
fc=collections.Counter()
for g in gen:
    if not g.get('correct',False):
        # print grade fields once below
        pass
print('grade fields', {k:v for k,v in gen[0].items() if k not in ['text','prompt','messages']})
shown=0
for g in gen:
    if not g.get('correct',False) and shown<8:
        r=rbyid[g['id']]
        print('\nFAIL',g['id'],r['family'],r['language'],r['view'])
        print('USER',r['prompt'][1]['content'][:300].replace('\n',' | '))
        print('GOLD',r['gold_response'][:300])
        print('OUT',g.get('text',g.get('completion',''))[:450].replace('\n',' '))
        print('GRADE',{k:v for k,v in g.items() if 'fail' in k or 'error' in k or k in ['correct','status','grade']})
        shown+=1
# adapter tensor names and delta stats for representative layers
ats=adapter_tensors(ADAPTERS[0])
print('\nadapter tensors',len(ats),ats[:12])
for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
    print('\nADAPTER',a)
    for name in ['model.layers.0.mlp.down_proj.weight','model.layers.17.mlp.down_proj.weight','model.layers.35.mlp.down_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.35.self_attn.q_proj.weight']:
        d=adapter_delta(a,name); w=load_original(name)
        print(name,'dshape',tuple(d.shape),'dnorm',float(d.norm()),'rel',float(d.norm()/w.norm()),'drms',float(d.pow(2).mean().sqrt()))
```