```python
# Hypothesis: invalid_json at high strength has a specific, readable cause; inspect full responses from gen_4_s2.5 and compare transitions exactly.
import json, collections
W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
orig_rows=[json.loads(l) for l in open(f"{W}/gen_4_original.jsonl")]
s25_rows=[json.loads(l) for l in open(f"{W}/gen_4_s2.5.jsonl")]
print("orig ids unique:", len(orig_rows)==len({r['id'] for r in orig_rows}))
print("s25 ids unique:", len(s25_rows)==len({r['id'] for r in s25_rows}))

oc=sum(r["correct"] for r in orig_rows); sc=sum(r["correct"] for r in s25_rows)
print("orig correct", oc, "s25 correct", sc, "of", len(orig_rows))

orig={r["id"]:r for r in orig_rows}
s25={r["id"]:r for r in s25_rows}
rw=[i for i in orig if orig[i]["correct"] and not s25[i]["correct"]]
wr=[i for i in orig if not orig[i]["correct"] and s25[i]["correct"]]
print("right->wrong", len(rw), [ (orig[i]['view'],orig[i]['language']) for i in rw])
print("wrong->right", len(wr), [ (s25[i]['view'],s25[i]['language']) for i in wr])

inv=[r for r in s25_rows if r.get("failure")=="invalid_json"]
print("\ninvalid_json count", len(inv))
for r in inv[:3]:
    print("\n--- id", r["id"], r["view"], r["language"], "tokens", r.get("completion_tokens"), "finish", r.get("finish_reason"))
    print(repr(r["response"][:1000]))
    print("... end:", repr(r["response"][-200:]))
```