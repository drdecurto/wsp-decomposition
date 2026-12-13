```python
# Hypothesis: the existing layer-35 MLP edit targets rational-string formatting; quantify its prior paired effect and inspect its magnitude before using the last two passes.
import os,json,numpy as np
w=os.getcwd()
for n in ["candidate_edit.json","paired_check_ids.json","baseline_ids.json","sweep_ids.json","slash_decision_items.json"]:
 p=os.path.join(w,n)
 if os.path.exists(p):
  x=json.load(open(p))
  print(n, str(x)[:1400])
def summarize(a,b):
 A=[json.loads(x) for x in open(w+"/"+a)]
 B=[json.loads(x) for x in open(w+"/"+b)]
 print(a,b,"n",len(A),len(B),"acc",sum(x["correct"] for x in A),sum(x["correct"] for x in B),
       "gain",sum(y["correct"]-x["correct"] for x,y in zip(A,B)),
       "w2r",sum(not x["correct"] and y["correct"] for x,y in zip(A,B)),
       "r2w",sum(x["correct"] and not y["correct"] for x,y in zip(A,B)))
 from collections import Counter
 print("failures",Counter(x.get("failure") for x in A),Counter(x.get("failure") for x in B))
summarize("gen_8_original.jsonl","gen_8_edited.jsonl")
for s in ["-4","-2","4"]:
 p=f"gen_4_s{s}.jsonl"
 if os.path.exists(w+"/"+p): summarize("gen_4_original.jsonl",p)
```