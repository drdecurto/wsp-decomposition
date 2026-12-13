import json, glob, os
W = "${WSP_ROOT}/wsp/runs"
runs = sorted(glob.glob(W + "/ockimi_zoo_v5*") + glob.glob(W + "/cc_opus55_zoo_v5*") + glob.glob(W + "/*mgsm*") + glob.glob(W + "/ockimi14*"))
print("run turns passes py_runs edited_tensors wall_h prompt_tok completion_tok")
for d in runs:
    try: s = json.load(open(d + "/state.json"))
    except Exception: continue
    ts = sorted(glob.glob(d + "/turns/*"))
    wall = (os.path.getmtime(ts[-1]) - os.path.getmtime(ts[0])) / 3600 if len(ts) > 1 else 0
    pt = ct = 0
    for f in ts:
        try:
            j = json.load(open(f)); u = j.get("usage") or {}
            pt += u.get("prompt_tokens", 0) or 0; ct += u.get("completion_tokens", 0) or 0
        except Exception: pass
    ed = len(os.listdir(d + "/work/edited")) if os.path.isdir(d + "/work/edited") else 0
    print(os.path.basename(d), s.get("turn"), s.get("passes_used"), s.get("py_runs"), ed, round(wall, 1), pt, ct)
