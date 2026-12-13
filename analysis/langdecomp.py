# Per-language (and boundary vs other views) decomposition of held-out gains: prompt-equivalent vs beyond-the-prompt.
import sys, os, json, random, collections
sys.path.insert(0, "${WSP_ROOT}/wsp/h")
from taskverify import verify
D = "${WSP_ROOT}/data/contrast13m_200"; E = "${WSP_ROOT}/wsp/eval"
inp = {json.loads(l)["id"]: json.loads(l) for l in open(D + "/test_eval12.jsonl")}
inp_pf = {json.loads(l)["id"]: json.loads(l) for l in open(D + "/test_eval12_promptfix.jsonl")}
def score(tag, pf=False):
    rows = inp_pf if pf else inp; out = {}
    for l in open(f"{E}/test_{tag}.jsonl"):
        x = json.loads(l); r = rows[x["id"]]
        out[x["id"]] = 1.0 if x.get("finish_reason") == "stop" and verify(r, x["response"]).get("correct") else 0.0
    return out
arms = json.loads(sys.argv[1])        # {"name": [tag, is_promptfix_inputs]}
S = {k: score(*v) for k, v in arms.items()}
ids = sorted(set.intersection(*[set(v) for v in S.values()]))
langs = sorted({inp[i]["language"] for i in ids})
contrasts = json.loads(sys.argv[2])   # [["label", "armB", "armA"]]  -> B - A
res = {"n": len(ids), "acc": {}, "contrasts": {}}
for a in S: res["acc"][a] = {L: round(sum(S[a][i] for i in ids if inp[i]["language"] == L) / sum(inp[i]["language"] == L for i in ids), 3) for L in langs}
rng = random.Random(0)
for lab, b, a in contrasts:
    per = {}
    for L in langs + ["ALL", "boundary", "non-boundary"]:
        sel = [i for i in ids if (L == "ALL") or (L == "boundary" and inp[i]["view"] == "boundary") or (L == "non-boundary" and inp[i]["view"] != "boundary") or inp[i]["language"] == L]
        g = collections.defaultdict(list)
        for i in sel: g[inp[i]["group_id"]].append(S[b][i] - S[a][i])
        keys = list(g); m = lambda ks: sum(sum(g[k]) for k in ks) / max(1, sum(len(g[k]) for k in ks))
        boot = sorted(m([rng.choice(keys) for _ in keys]) for _ in range(2000))
        per[L] = [round(m(keys), 3), round(boot[50], 3), round(boot[1949], 3)]
    res["contrasts"][lab] = per
    print(lab, "ALL", per["ALL"], "boundary", per["boundary"], "non-boundary", per["non-boundary"])
    print("   ", {L: per[L][0] for L in langs})
json.dump(res, open(E + "/langdecomp.json", "w"), indent=1)
