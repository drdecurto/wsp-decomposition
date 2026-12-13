```python
# Hypothesis: inspect actual gen_1 failures (boundary null, decimal answers) to confirm mechanism before designing edits.
import json, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_1.jsonl")]
print(len(rows), rows[0].keys())
# find boundary wrong_facts rows with '?' in facts
cnt=0
for r in rows:
    if r.get("view")=="boundary" and not r.get("correct") and r.get("grade",{}).get("wrong_facts"):
        txt=r.get("text","")
        if "?" in txt:
            cnt+=1
            if cnt<=3:
                print("\n----", r["id"], r["family"], r["language"])
                print(txt[:600])
print("boundary wrong_facts with ?: ", cnt)
```