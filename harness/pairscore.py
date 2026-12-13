# Paired comparison by verify: pass@1 of rollout sets on test_eval12 and cluster-bootstrap (over problem group_id) CI of B-A.
# usage: pairscore.py A.jsonl[:inputs.jsonl] B.jsonl[:inputs.jsonl] ...  (first is the reference)
import sys, os, json, random, collections
sys.path.insert(0, os.path.expanduser("~/probeforge/src")); sys.path.insert(0, "${WSP_ROOT}/wsp/h")
from taskverify import verify
D="${WSP_ROOT}/data/contrast13m_200/test_eval12.jsonl"
def score(spec):
    f, inp = (spec.split(":") + [D])[:2]
    rows = {json.loads(l)["id"]: json.loads(l) for l in open(inp)}
    out = {}
    for l in open(f):
        x = json.loads(l); r = rows[x["id"]]
        out[x["id"]] = (r["group_id"], 1.0 if x.get("finish_reason") == "stop" and verify(r, x["response"]).get("correct") else 0.0)
    return out
ref = score(sys.argv[1]); name = lambda s: os.path.basename(s.split(":")[0]).replace("test_", "").replace(".jsonl", "")
print(f"{name(sys.argv[1]):28s} pass@1 {sum(v for _, v in ref.values())/len(ref):.3f} n={len(ref)}")
for spec in sys.argv[2:]:
    b = score(spec); ids = [i for i in ref if i in b]
    g = collections.defaultdict(list)
    for i in ids: g[ref[i][0]].append(b[i][1] - ref[i][1])
    keys = list(g); rng = random.Random(0); n = len(ids)
    def m(ks): s = [d for k in ks for d in g[k]]; return sum(s) / len(s)
    boot = sorted(m([rng.choice(keys) for _ in keys]) for _ in range(2000))
    print(f"{name(spec):28s} pass@1 {sum(b[i][1] for i in ids)/n:.3f} n={n}  diff {m(keys):+.3f} [{boot[50]:+.3f}, {boot[1949]:+.3f}]  ({len(keys)} groups)")
