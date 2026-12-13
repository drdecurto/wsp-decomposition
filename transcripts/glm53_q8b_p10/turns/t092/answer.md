```python
# Analyze integer_programming wrong_answer failures: keys vs values vs formatting
import json, re
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(PRACT) as f:
    pmap = {json.loads(l)["id"]: json.loads(l) for l in f}
with open(f"{WORK}/gen_0.jsonl") as f:
    data = [json.loads(l) for l in f]

def parse_model(text):
    """Best-effort parse of model JSON text."""
    try:
        return json.loads(text), "ok"
    except Exception as e:
        return None, f"invalid_json: {e}"

# --- IP family analysis ---
ip_rows = [d for d in data if pmap[d["id"]]["family"] == "integer_programming"]
print(f"IP total: {len(ip_rows)}, correct: {sum(1 for d in ip_rows if d['grade']=='correct')}")

for d in ip_rows:
    p = pmap[d["id"]]
    g = p["gold_response"]
    mt, err = parse_model(d["text"]) if d["grade"] != "correct" else (None, None)
    if d["grade"] != "correct":
        print(f"--- id={d['id']} grade={d['grade']} failures={d['failures']}")
        if err:
            print(f"  parse error: {err}")
            # show beginning and end of text
            t = d["text"]
            print(f"  text[:300]: {t[:300]}")
            print(f"  text[-200:]: {t[-200:]} len={len(t)}")
        else:
            ma = mt.get("answer")
            ga = g.get("answer")
            if ma is None:
                print(f"  model has no 'answer' key; keys={list(mt.keys())}")
            else:
                # compare
                print(f"  model answer: {json.dumps(ma)}")
                print(f"  gold answer:  {json.dumps(ga)}")
        print()
```