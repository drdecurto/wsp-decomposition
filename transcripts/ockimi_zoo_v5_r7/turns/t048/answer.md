```python
# Candidate 5: amplify only the shared exact-rational output direction while removing schema-destabilizing late changes.
# v2 mined/random are nearly identical here; use their shared rank-4 up/gate subspace and v4-supported down projection.
# Restrict to final-layer gate/up (the edit that improved gold likelihood) and final o/v pathways, avoiding layer30 boundary regressions.
for n in edited(): drop_edit(n)
# Compare all candidate components on the known diagnostic case where an edit converted decimal to exact rational.
case='0250b0d9c5b6d517c1a8aa5a'
for fn in ['gen_7_original.jsonl','gen_7_s0.5.jsonl','gen_7_s1.jsonl','gen_7_s2.jsonl','gen_7_s3.jsonl','gen_7_s4.jsonl']:
 d={r['id']:r for r in map(json.loads,open(fn))}; r=d[case]
 print(fn,r['correct'],r['response'][:240])
# Find whether simple late-layer MLP components generated exact rationals elsewhere
for fn in ['gen_3_s1.5.jsonl','gen_6_s4.jsonl']:
 ed=list(map(json.loads,open(fn))); od={r['id']:r for r in map(json.loads,open(fn.replace('_s1.5','_original').replace('_s4','_original')))}
 exact=0; changes=0
 for r in ed:
  if r['response']!=od[r['id']]['response']: changes+=1
  if '/' in r['response'] and '/' not in od[r['id']]['response']: exact+=1
 print(fn,'changed',changes,'new slash',exact)
# use shared v2 rank4 gate/up + full v2 down and rank4 attention v/o at layer35
sel5=[(35,'mlp.gate_proj',4),(35,'mlp.up_proj',4),(35,'mlp.down_proj',4),(35,'self_attn.v_proj',4),(35,'self_attn.o_proj',4)]
meta5=[]
for l,p,rk in sel5:
 n=f'model.layers.{l}.{p}.weight'; d1,_=lora_trunc('v2_mined',n,rk); d2,_=lora_trunc('v2_random',n,rk)
 # robust mean is justified specifically here: independent data selections have cosine .87-.95
 d=(d1+d2)/2; o=load_original(n); save_edit(n,o+d)
 meta5.append({'name':n,'rank':rk,'delta_norm':float(d.norm()),'orig_norm':float(o.norm()),'relative':float(d.norm()/o.norm()),'cross_data_cosine':cosd(d1,d2)})
print(json.dumps(meta5,indent=2));open('candidate5_meta.json','w').write(json.dumps(meta5,indent=2))
```