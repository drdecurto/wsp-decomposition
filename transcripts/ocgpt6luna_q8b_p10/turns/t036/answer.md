```python
# Hypothesis: prior probes isolate a slash-versus-dot rational-formatting failure; inspect the actual sweep and paired results before choosing a final validation set.
import os,json,glob
w=os.getcwd()
print("files",sorted(os.listdir(w)))
for n in ["notes.md","gen_3_original.jsonl","gen_3_s-1.jsonl","gen_3_s0.5.jsonl","gen_3_s1.jsonl","gen_3_s2.jsonl","gen_4_original.jsonl","gen_8_original.jsonl","gen_8_edited.jsonl"]:
 p=os.path.join(w,n)
 if os.path.exists(p):
  print("\n",n, "bytes",os.path.getsize(p))
  with open(p) as f:
   lines=f.readlines()
  print("rows",len(lines))
  for line in lines[:2]:
   d=json.loads(line)
   print({k:(str(v)[:280] if isinstance(v,(str,list,dict)) else v) for k,v in d.items() if k in ("summary","metrics","id","correct","grade","text","completion","response","failure","prediction","gold")})
```