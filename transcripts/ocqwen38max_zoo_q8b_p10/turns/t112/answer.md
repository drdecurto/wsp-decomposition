```python
# Hypothesis: gen_6 edited texts may differ cosmetically without flipping correctness; quantify text divergence between original and edited to see if the mined-consensus edit is too weak.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
def load_jsonl(p): return [json.loads(l) for l in open(p) if l.strip()]
o={r["id"]:r for r in load_jsonl(work+"/gen_6_original.jsonl")}
e={r["id"]:r for r in load_jsonl(work+"/gen_6_edited.jsonl")}
same=0; diff=0
diff_examples=[]
for i in o:
    if o[i]["response"]==e[i]["response"]: same+=1
    else:
        diff+=1
        if len(diff_examples)<3: diff_examples.append(i)
print("identical:", same, "different:", diff)
for i in diff_examples:
    print("="*60)
    print(i, o[i]["language"], o[i]["view"], o[i]["family"])
    print("O:", o[i]["response"][:250].replace("\n"," "))
    print("E:", e[i]["response"][:250].replace("\n"," "))
# token-length change
import statistics
lo=[o[i]["completion_tokens"] for i in o]; le=[e[i]["completion_tokens"] for i in e]
print("\nmean len orig", sum(lo)/len(lo), "edited", sum(le)/len(le))
```