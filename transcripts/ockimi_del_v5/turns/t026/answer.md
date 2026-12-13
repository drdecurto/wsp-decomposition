```python
# Inspect tokenizer variants and rank neurons specifically for JSON null versus quoted question-mark token sequences.
import numpy as np,json,torch,collections,os
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work';F=WORK+'/fwd_2'
for s in ['?','"?','null',' null','?"','": "?"','": null']:
 e=tok.encode(s);print(repr(s),e.ids,[tok.decode([i]) for i in e.ids])
# In generated q contexts the immediate token is usually ? (after an opening quote); null requires dropping quote earlier.
# Use both ?-over-null and quote-over-null directions and conservative neuron scores.
lm=load_original('lm_head.weight').float();meta=json.load(open(WORK+'/tf_meta.json'));qmask=np.array([m['case']=='q' for m in meta])
for a,b,label in [('?','null','q-null'),('"','null','quote-null'),('?"','null','qclose-null')]:
 ai=tok.encode(a).ids[-1];bi=tok.encode(b).ids[-1];d=lm[ai]-lm[bi]
 rr=[]
 for l in range(28,36):
  act=np.load(F+f'/mlp_act_L{l}.npy')[qmask]
  down=load_original(f'model.layers.{l}.mlp.down_proj.weight').float();s=(d@down).numpy();c=act*s
  mean=c.mean(0);q25=np.quantile(c,.25,axis=0);pos=(c>0).mean(0)
  for j in np.argsort(mean)[-8:][::-1]:rr.append((float(mean[j]),l,int(j),float(q25[j]),float(pos[j]),float(act[:,j].mean()),float(s[j])))
 print('\n',label,'top mean,L,n,q25,pos,act,score')
 for x in sorted(rr,reverse=True)[:20]:print(tuple(round(v,4) if isinstance(v,float) else v for v in x))
# Analyze null-only conversion potential in sweep: how many q strings converted at strength 2?
ed=[json.loads(x) for x in open(WORK+'/gen_3_s2.jsonl')];orig=[json.loads(x) for x in open(WORK+'/gen_3_original.jsonl')]
print('sweep2 q outputs orig/edit',sum('?"' in o['response'] or '"?"' in o['response'] for o in orig),sum('?"' in e['response'] or '"?"' in e['response'] for e in ed))
for o,e in zip(orig,ed):
 if o['failure']=='wrong_facts' and o['response']!=e['response']:
  print('OF',o['response'][:230].replace('\n',' '));print('EF',e['response'][:230].replace('\n',' '))
```