```python
# Interpret the causal direction and the new high-dose failure mode; write persistent notes.
rs4=[json.loads(x) for x in open('gen_3_s4.jsonl')]
for fail in ['wrong_schema','invalid_json','cut_at_max_tokens']:
 xx=[r for r in rs4 if r['failure']==fail]
 print('\nFAIL',fail,len(xx))
 for r in xx[:4]: print(r['id'],repr(r['response'][-260:]),'len',r['completion_tokens'])
# Logit-lens weight analysis of the leading down_proj output direction
E=load_original('lm_head.weight').numpy()
z=E@Uc[:,0]
enc=tok
vocab=[enc.id_to_token(i) for i in range(E.shape[0])]
for label,ix in [('promoted',np.argsort(z)[-30:][::-1]),('suppressed',np.argsort(z)[:30])]:
 print(label,[(vocab[i],round(float(z[i]),4)) for i in ix])
print('top MLP neurons in right singular direction',[(int(i),round(float(Vtc[0,i]),5)) for i in np.argsort(np.abs(Vtc[0]))[-25:][::-1]])
# Singular spectra of v4c averaged update and per-seed top direction alignment
Ds=[]
for ad in ['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']:
 dd=adapter_delta(ad,name).numpy(); Ds.append(dd)
 ua,sa,va=sla.svd(dd,full_matrices=False,check_finite=False)
 print(ad,'S',sa[:6],'top-left cos current',float(ua[:,0]@Uc[:,0]),'top-right cos',float(va[0]@Vtc[0]))
Dm=sum(Ds)/3
print('D vs mean cos',np.sum(Dclean*Dm)/np.linalg.norm(Dclean)/np.linalg.norm(Dm),'reg multiplier',np.sum(Dclean*Dm)/np.sum(Dm*Dm))
notes='''# Findings\n- Original tune128 accuracy 18/128=14.06%; failures 88 wrong_answer, 14 wrong_status, 8 wrong_facts.\n- Current only tensor layers.39.mlp.down_proj, rank effectively low (top1 82.8% energy, top4 94.1%), norm 0.8166, relative 0.00372. Dose response: alpha .5/1/2/3/4 => acc 14.06/14.84/17.19/22.66/28.91%; at alpha4 22 wrong->right vs 3 right->wrong. Main gain wrong_answer 88->56 and status 14->4; schema errors emerge at alpha4 (23).\n- Current direction has cosine .785/.806/.817 with the three v4c down39 updates; strongest shared v4c mechanism.\n- Practice actual families affine/energy/mean/product/rate/variance; transfer rectangle/system/workrate; test journey/production/interest.\n'''
open('notes.md','w').write(notes)
print('notes written')
```