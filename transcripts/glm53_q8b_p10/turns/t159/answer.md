```python
import json
from fractions import Fraction

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d

def compare_row(r):
    gold = P.get(r["id"])
    if gold is None:
        return None
    try:
        m = json.loads(r["response"])
        g = json.loads(gold["gold_response"])
    except Exception as e:
        return ("parse_error", str(e)[:100])
    
    # compare each field
    result = []
    for key in ["status", "answer", "facts"]:
        if key == "answer":
            ma = m.get("answer", {})
            ga = g.get("answer", {})
            if isinstance(ma, dict) and isinstance(ga, dict):
                for k in set(ma.keys()) | set(ga.keys()):
                    mv = ma.get(k)
                    gv = ga.get(k)
                    if isinstance(mv, str) and isinstance(gv, str):
                        try:
                            mfrac = Fraction(mv)
                            gfrac = Fraction(gv)
                            if mfrac == gfrac:
                                continue  # equal as rationals
                            else:
                                result.append((k, mv, gv, "different_rationals"))
                        except Exception:
                            result.append((k, mv, gv, "unparseable"))
                    elif isinstance(mv, (int, float)) and isinstance(gv, (int, float)):
                        try:
                            mfrac = Fraction(str(mv))
                            gfrac = Fraction(str(gv))
                            if mfrac == gfrac:
                                continue
                            else:
                                result.append((k, mv, gv, "different_rationals"))
                        except Exception:
                            result.append((k, mv, gv, "unparseable"))
                    else:
                        result.append((k, mv, gv, "type_mismatch"))
    return result

# Show a few examples
for r in rows[:10]:
    res = compare_row(r)
    if res and len(res) > 0:
        print(f"--- id={r['id'][:12]} family={r['family']} view={r['view']} lang={r['language']}")
        for item in res:
            print(f"    key={item[0]} model={item[1]} gold={item[2]} reason={item[3]}")
        print()
```