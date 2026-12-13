# Generate + score MGSM rows against a running vLLM server. usage: mgsm_eval.py <port> <served name> <rows.jsonl> <out.jsonl> [system_suffix]
import sys, json, os
sys.path.insert(0, "${WSP_ROOT}/wsp/h"); sys.path.insert(0, os.path.expanduser("~/probeforge/src"))
from concurrent.futures import ThreadPoolExecutor
from contrastforge.collect import APIBackend
from taskverify import verify
port, name, inp, out = sys.argv[1:5]; suffix = sys.argv[5] if len(sys.argv) > 5 else ""
rows = [json.loads(l) for l in open(inp)]
be = APIBackend(name, f"http://localhost:{port}/v1", api_extra={"chat_template_kwargs": {"enable_thinking": False}})
def one(r):
    rr = dict(r)
    if suffix: rr["prompt"] = [dict(m, content=m["content"] + suffix) if m["role"] == "system" else m for m in r["prompt"]]
    res = be.generate(rr, 512, 0, 0.0); c = verify(r, res["response"])
    return {"id": r["id"], "group_id": r["group_id"], "language": r["language"], "split": r["split"], "response": res["response"],
            "finish_reason": res["finish_reason"], "correct": bool(c["correct"]) and res["finish_reason"] == "stop",
            "lenient_correct": bool(c["lenient_correct"]), "reason": c["reason"], "completion_tokens": (res.get("usage") or {}).get("completion_tokens")}
with ThreadPoolExecutor(96) as ex: recs = list(ex.map(one, rows))
with open(out, "w") as f:
    for x in recs: f.write(json.dumps(x, ensure_ascii=False) + "\n")
import collections
for sp in sorted({x["split"] for x in recs}):
    R = [x for x in recs if x["split"] == sp]; n = len(R)
    print(f"{sp}: strict {sum(x['correct'] for x in R)/n:.3f} lenient {sum(x['lenient_correct'] for x in R)/n:.3f} n={n} "
          f"reasons {dict(collections.Counter(x['reason'] for x in R))} length {sum(x['finish_reason']=='length' for x in R)}")
    by = collections.defaultdict(list)
    for x in R: by[x["language"]].append(x)
    print("   strict ", {k: round(sum(y['correct'] for y in v)/len(v), 2) for k, v in sorted(by.items())})
    print("   lenient", {k: round(sum(y['lenient_correct'] for y in v)/len(v), 2) for k, v in sorted(by.items())})
