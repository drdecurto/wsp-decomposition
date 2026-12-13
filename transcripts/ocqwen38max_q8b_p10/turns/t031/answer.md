```python
# Hypothesis: inspect existing work artifacts and practice stats to recover state after restart and plan next forward pass.
import os, json, glob, textwrap, itertools, collections, pathlib, sys

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")

print("== top-level work ==")
for p in sorted(WORK.iterdir()):
    print(("DIR " if p.is_dir() else "FILE") , p.name, "" if p.is_dir() else p.stat().st_size)

print("\n== notes.md ==")
notes = WORK / "notes.md"
print(notes.read_text()[:2000] if notes.exists() else "(missing)")

print("\n== fwd meta summaries ==")
for d in sorted(WORK.glob("fwd_*")):
    meta_p = d / "meta.json"
    if meta_p.exists():
        try:
            meta = json.loads(meta_p.read_text())
        except Exception as e:
            print(d.name, "bad meta", e); continue
        keep = {k: meta.get(k) for k in ["type","model","return","n_texts","n_items","n_chats","token_logprobs","hidden_states","mlp_act","pool"] if k in meta}
        # Also show text/item counts if present under other keys
        for k in ["texts","items","chats"]:
            if k in meta and isinstance(meta[k], list):
                keep[k] = len(meta[k])
        files = [x.name for x in d.iterdir() if x.suffix in {".npy",".json"}][:20]
        print(d.name, keep, "files:", files[:10])

print("\n== gen summaries ==")
for gf in sorted(WORK.glob("gen_*.jsonl")):
    n=0; grades=collections.Counter(); langs=collections.Counter(); views=collections.Counter(); fams=collections.Counter(); cut=0
    with gf.open() as f:
        for line in f:
            try:
                row=json.loads(line)
            except:
                continue
            n+=1
            g=row.get("grade") or row.get("grading") or {}
            ok = g.get("ok") if isinstance(g, dict) else row.get("ok")
            grades[str(ok)] += 1
            if isinstance(g, dict):
                for fail in g.get("failure_types", []): grades[f"fail:{fail}"] += 1
            if row.get("cut_at_max_tokens"): cut += 1
            langs[row.get("language","?")] += 1
            views[row.get("view","?")] += 1
            fams[row.get("family","?")] += 1
    print(gf.name, "rows", n, "ok", dict(grades), "cut", cut)
    print("  views:", dict(views))
    print("  families:", dict(fams))

print("\n== practice stats ==")
stats_p = PRAC / "stats.json"
if stats_p.exists():
    stats = json.loads(stats_p.read_text())
    print(json.dumps(stats, ensure_ascii=False)[:4000])

print("\n== one practice row ==")
with (PRAC/"practice.jsonl").open() as f:
    row = json.loads(f.readline())
print({k: (str(v)[:300] if not isinstance(v, (dict,list)) else v) for k,v in row.items()})
```