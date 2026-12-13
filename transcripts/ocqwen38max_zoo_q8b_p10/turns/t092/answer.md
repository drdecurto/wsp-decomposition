```python
# Hypothesis: existing gen_*.jsonl files contain enough results to infer previous sweeps; summarize them compactly.
import json, os, collections, math
work = "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"

def read_jsonl(path, max_lines=None):
    rows=[]
    with open(path) as f:
        for i,line in enumerate(f):
            if max_lines is not None and i>=max_lines: break
            line=line.strip()
            if not line: continue
            rows.append(json.loads(line))
    return rows

for f in sorted(os.listdir(work)):
    if f.startswith("gen_") and f.endswith(".jsonl"):
        p=os.path.join(work,f)
        rows=read_jsonl(p, max_lines=5)
        full_len=sum(1 for _ in open(p))
        print("\n==", f, "lines", full_len)
        if rows:
            print("keys:", sorted(rows[0].keys()))
            # if grade exists, count correct
        # read all for metrics if not too big
        rows=read_jsonl(p)
        if rows and "correct" in rows[0]:
            c=sum(bool(r.get("correct")) for r in rows)
            print("acc", c/len(rows), "n", len(rows))
        elif rows and "grade" in rows[0] and isinstance(rows[0]["grade"], dict):
            c=sum(bool(r["grade"].get("correct")) for r in rows)
            print("acc", c/len(rows), "n", len(rows))
        # sample one
        s=json.dumps(rows[0], ensure_ascii=False)[:500]
        print("sample:", s)
```