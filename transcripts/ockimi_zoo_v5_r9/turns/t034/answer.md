```python
# Hypothesis: earlier attention/MLP adaptations, not late down-projection output directions, carry the reusable contract repair; inspect reproducibility rankings and the untested layer-30 candidate.
import torch, numpy as np, json, os, collections, itertools, math
for name in ['stats_down','common','alloc','meta4','meta5','direction_logit_records','hstates']:
 if name in globals():
  x=globals()[name]
  print('\nVAR',name,type(x))
  if isinstance(x,dict): print('keys',list(x)[:30])
  elif hasattr(x,'shape'): print('shape',x.shape)
  else: print(str(x)[:1500])
print('\nCANDIDATE4',open(work+'/candidate4_meta.json').read())
# inspect stats_down in compact form
sd=globals().get('stats_down')
if isinstance(sd,dict):
 for k,v in sd.items():
  print('sd',k,type(v),getattr(v,'shape',None),str(v)[:500])
# quantify fact errors as quote/type vs actual copied value
for fn in ['gen_1.jsonl','gen_8_original.jsonl']:
 gs=[json.loads(x) for x in open(work+'/'+fn)]; c=collections.Counter(); ex={}
 for g in gs:
  r=rows[g['id']]; go=json.loads(r['gold_response'])
  try:o=json.loads(g['response'])
  except:continue
  if o.get('facts')!=go['facts'] and isinstance(o.get('facts'),dict):
   of=o['facts']; gf=go['facts']
   if set(of)==set(gf):
    dif=[k for k in gf if of[k]!=gf[k]]
    if all(str(of[k])==str(gf[k]) for k in dif): typ='quote_only'
    elif all((of[k]=='?' and gf[k] is None) or str(of[k])==str(gf[k]) for k in dif):typ='missing_question_mark'
    else:typ='value_or_null_other'
   else:typ='keys'
   c[typ]+=1;ex.setdefault(typ,(r['id'],of,gf))
 print(fn,c)
 for k,v in ex.items():print(k,str(v)[:500])
```