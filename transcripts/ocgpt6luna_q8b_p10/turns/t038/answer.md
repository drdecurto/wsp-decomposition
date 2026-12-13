```python
# Hypothesis: the candidate edit has no measurable broad effect, so inspect prior rational-focused probes and the actual edit size to choose one meaningful final causal test.
import os,json,numpy as np,glob
w=os.getcwd()
for d in sorted(glob.glob(w+"/fwd_*")):
 print("\n",os.path.basename(d),os.listdir(d))
 mp=os.path.join(d,"meta.json")
 if os.path.exists(mp): print(open(mp).read()[:1200])
for n in ["gen_1.jsonl","gen_3_original.jsonl","gen_4_original.jsonl"]:
 p=os.path.join(w,n)
 if os.path.exists(p):
  rows=[json.loads(x) for x in open(p)]
  print("\n",n,len(rows), "acc",sum(x["correct"] for x in rows))
  for x in rows[:3]:
   print(x["id"],x.get("failure"),x.get("response","")[:240].replace("\n"," "))
try:
 a=load_original("model.layers.35.mlp.down_proj.weight")
 b=load("model.layers.35.mlp.down_proj.weight")
 d=b-a
 print("edit shape",tuple(a.shape),"norm/orig",float(d.norm()/a.norm()),"max",float(d.abs().max()),"nonzero",int((d!=0).sum()))
 print("candidate features/metadata",json.load(open(w+"/candidate_edit.json")))
except Exception as e: print("tensor diff",repr(e))
```