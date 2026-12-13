```python
# Hypothesis: gen_5_s1 (strength-1 of whatever edit was saved at pass 5) may be identical to original text; diffing responses tells us if the current edit does anything.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
def load_jsonl(p): return [json.loads(l) for l in open(p) if l.strip()]
orig={r["id"]:r for r in load_jsonl(work+"/gen_5_original.jsonl")}
for f in ["gen_5_s1.jsonl","gen_5_s2.jsonl","gen_5_s2.5.jsonl","gen_5_s3.jsonl"]:
    rows={r["id"]:r for r in load_jsonl(work+"/"+f)}
    same_text=sum(1 for i,r in rows.items() if r["response"]==orig[i]["response"])
    same_corr=sum(1 for i,r in rows.items() if r["correct"]==orig[i]["correct"])
    # example where text differs
    diff_ids=[i for i,r in rows.items() if r["response"]!=orig[i]["response"]]
    print(f, "identical_text", same_text, "/", len(rows), "same_correct", same_corr, "first_diff:", diff_ids[:3])
    if diff_ids:
        i=diff_ids[0]
        print("  ORIG:", orig[i]["response"][:180].replace("\n"," "))
        print("  EDIT:", rows[i]["response"][:180].replace("\n"," "))
```