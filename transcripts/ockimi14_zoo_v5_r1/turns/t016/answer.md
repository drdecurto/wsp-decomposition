```python
# Localize the learned exact-rational circuit by reading logit-aligned LoRA output directions.
# Each delta W is added to W: +delta W*x changes the residual by +B(Ax); B columns are residual directions for down/o,
# while q/k/v/gate/up B columns are internal directions. Compare output-side B vectors to the vocabulary decoder.
# This is weight-only analysis, not a forward simulation.
import numpy as np, torch, gc, ctypes, json, os
# tokenize rational/decimal fragments for later direction readout
cands=['/','0','1','2','3','4','5','6','7','8','9','.',' /','1/','2/','3/','4/','5/','6/','7/','8/','9/','/2','/3','/4','/5','/6','/7','/8','/9','.0','.5','null','needs_clarification','solved']
enc={s:tok.encode(s,add_special_tokens=False) for s in cands}
print({s:e for s,e in enc.items() if len(e)==1})
# Probe save format on the smallest useful tensor first, then restore if needed.
print('edit dir',glob.glob(work+'/edited/*'))
B,A,sc=adapter_factors('sftv4c_14b_s1','model.layers.39.mlp.down_proj.weight')
print('last down B stats',B.shape,float(B.norm()),float(A.norm()),'scale',sc)
# Direct cross-recipe consensus at tensor level, plus similarity between task-only and mixed recipes.
def dotfac(f1,f2):
 B1,A1,s1=f1;B2,A2,s2=f2
 return s1*s2*np.trace(B1.numpy().T@B2.numpy()@A2.numpy()@A1.numpy().T)
# compare v4c mean against v2 mean at selected tensors (small memory)
selnames=['model.layers.39.mlp.down_proj.weight','model.layers.39.mlp.gate_proj.weight','model.layers.29.self_attn.o_proj.weight','model.layers.20.mlp.down_proj.weight']
for nm in selnames:
 fs={ad:adapter_factors(ad,nm) for ad in ['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2','sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']}
 cross=[]
 for a in list(fs)[:3]:
  for b in list(fs)[3:]:cross.append(dotfac(fs[a],fs[b])/np.sqrt(dotfac(fs[a],fs[a])*dotfac(fs[b],fs[b])))
 print(nm,'v2-v4c cosine',round(float(np.mean(cross)),3),'range',np.round([min(cross),max(cross)],3))
# inspect q/k/v/o tensor shape semantics
for p in ['q_proj','k_proj','v_proj','o_proj']:
 nm=f'model.layers.39.self_attn.{p}.weight';print(nm,load_original(nm).shape)
open(datadir+'/notes.md','a').write('\nBaseline approximate numeric answers: 116/512 (42 affine,50 rate). Arithmetic/status failures concentrated energy/mean/product/variance. LoRA consensus strongest in down_proj; top final-layer 39 down/gate/up and late o_proj.\n')
```