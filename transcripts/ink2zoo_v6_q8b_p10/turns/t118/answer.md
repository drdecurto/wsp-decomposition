```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for s in ["s1","s2","s4"]:
    rows = [json.loads(l) for l in open(work + f"/gen_2_{s}.jsonl")]
    inv = [r for r in rows if r["failure"]=="invalid_json"]
    numnum = 0
    for r in inv:
        try:
            j = json.loads(r["response"])
            def walk(o):
                global numnum
                if isinstance(o, dict):
                    for v in o.values(): walk(v)
                elif isinstance(o, list):
                    for v in o: walk(v)
                elif isinstance(o, (int, float)): numnum += 1
            walk(j)
        except Exception as e:
            pass
    print(s, "invalid:", len(inv))
```