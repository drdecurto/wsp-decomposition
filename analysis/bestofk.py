# Transfer-check gain vs held-out gain over v5 zoo replicate runs; best-of-k selection by transfer check (exact expectation over subsets).
import json, glob, os, re, itertools, statistics as st
W = "${WSP_ROOT}/wsp"
def held(tag):
    for f in sorted(glob.glob(W + "/logs/wsp-eval-*.out")):
        t = open(f).read()
        if f"RES {tag} " in t:
            m = re.findall(r"CMP (-?[\d.]+)", t); return float(m[-1]) if m else None
    return None
def tc(run):
    a, b = W + f"/runs/{run}/work/gen_transfer-check_original.jsonl", W + f"/runs/{run}/work/gen_transfer-check_edited.jsonl"
    if not (os.path.exists(a) and os.path.exists(b)): return None
    o = {json.loads(l)["id"]: json.loads(l)["correct"] for l in open(a)}; e = {json.loads(l)["id"]: json.loads(l)["correct"] for l in open(b)}
    ids = [i for i in o if i in e]; return sum(int(e[i]) - int(o[i]) for i in ids) / len(ids)
rows = []
for prog, pat, tagfn in [("kimi", "ockimi_zoo_v5_*", lambda r: "ockimi_zoo_v5" if r == "ockimi_zoo_v5_q8b_p10" else r),
                         ("claude", "cc_opus55_zoo_v5_*", lambda r: "cc_opus55_zoo_v5" if r == "cc_opus55_zoo_v5_q8b_p10" else r)]:
    for d in sorted(glob.glob(W + "/runs/" + pat)):
        r = os.path.basename(d)
        if not os.path.exists(d + "/STOP"): continue
        kept = bool(os.listdir(d + "/work/edited")) if os.path.isdir(d + "/work/edited") else False
        h = held(tagfn(r)) if kept else 0.0
        rows.append(dict(prog=prog, run=r, kept=kept, transfer=tc(r), held=h))
for x in rows: print(x)
for prog in ["kimi", "claude"]:
    R = [x for x in rows if x["prog"] == prog and x["held"] is not None]
    n = len(R); print(f"\n{prog}: n={n}, mean held {st.mean(x['held'] for x in R):.3f}, success(>.05) {sum(x['held']>.05 for x in R)}/{n}")
    T = [x for x in R if x["transfer"] is not None and x["kept"]]
    if len(T) > 2:
        from scipy.stats import spearmanr, pearsonr
        print("  transfer vs held (kept edits): spearman %.2f pearson %.2f n=%d" % (spearmanr([x["transfer"] for x in T], [x["held"] for x in T])[0], pearsonr([x["transfer"] for x in T], [x["held"] for x in T])[0], len(T)))
    key = lambda x: x["transfer"] if (x["kept"] and x["transfer"] is not None) else -1
    for k in [1, 2, 3, 4]:
        if k > n: break
        sel = [max(c, key=key)["held"] for c in itertools.combinations(R, k)]
        print(f"  best-of-{k} by transfer check: expected held {st.mean(sel):.3f}, P(>.05) {sum(s>.05 for s in sel)/len(sel):.2f}")
