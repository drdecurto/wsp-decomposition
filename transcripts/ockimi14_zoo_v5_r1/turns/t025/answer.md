```python
# Summarize B dose-response and diagnose its new schema errors before choosing a safer mechanism.
for a in ['1','2','4']:
 gg=[json.loads(x) for x in open(work+f'/gen_3_s{a}.jsonl')]
 print('\nB strength',a,'family',{f:(sum(x['correct'] for x in gg if x['family']==f),sum(x['family']==f for x in gg)) for f in sorted(set(x['family'] for x in gg))})
 print('language',{l:round(np.mean([x['correct'] for x in gg if x['language']==l]),2) for l in sorted(set(x['language'] for x in gg))})
 if a=='4':
  for x in gg:
   if x['failure'] in ['wrong_schema','invalid_json']:
    print('BAD',x['family'],x['view'],x['failure'],short(x['response'],430))
    if sum(1 for y in gg[:gg.index(x)+1] if y['failure'] in ['wrong_schema','invalid_json'])>=5:break
# measure output formatting features across strength to link late edits to contract/rational behavior
for label,path in [('orig','gen_3_original.jsonl'),('A3','gen_2_s3.jsonl'),('B2','gen_3_s2.jsonl'),('B4','gen_3_s4.jsonl')]:
 gg=[json.loads(x) for x in open(work+'/'+path)]
 cnt=collections.Counter()
 for x in gg:
  s=x['response'];cnt['n']+=1;cnt['has_fraction']+=('/' in s);cnt['has_null']+=('null' in s);cnt['numeric_facts']+=bool(re.search(r'"facts"\s*:\s*\{[^\}]*:\s*\d',s));cnt['exact_keys']+=all(k in s for k in ['status','answer','facts','explanation'])
 print(label,cnt)
# inspect tensor deltas' spectral structure: how much of B sits in top singular directions, and cross-seed common rank.
for nm in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.self_attn.o_proj.weight','model.layers.39.self_attn.q_proj.weight']:
 print('\n',nm)
 ds=[]
 for ad in recipes['v4c']:
  d=adapter_delta(ad,nm);ds.append(d)
  sv=torch.linalg.svdvals(d)
  print(ad,'rel',round(float(d.norm()/load_original(nm).norm()),5),'top1/share',round(float(sv[0]**2/(sv**2).sum()),3),'top4/share',round(float((sv[:4]**2).sum()/(sv**2).sum()),3),'sv',np.round(sv[:5].numpy(),5))
 del ds;gc.collect()
open(datadir+'/notes.md','a').write('\nB full single-seed same8 sweep: a1 .1406, a2 .1719 (+4-0), a4 .2891 (+22-3), but 23 wrong_schema+1 invalid at a4; strong status improvement, unstable overamplification.\n')
```