```python
# Hypothesis: inspect practice data, stats, tensor names, and config to plan the first diagnostic generation pass.
import json, os, collections

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"

print("work exists:", os.path.isdir(work))
if os.path.isdir(work):
    print("work contents:", sorted(os.listdir(work))[:20])

stats_path = os.path.join(practice, "stats.json")
stats = json.load(open(stats_path))
print("\nstats keys:", list(stats.keys()))
print("stats sample:", json.dumps(stats, ensure_ascii=False)[:2000])

rows = []
with open(os.path.join(practice, "practice.jsonl")) as f:
    for i, line in enumerate(f):
        if i >= 2:
            break
        rows.append(json.loads(line))

for r in rows:
    print("\nROW id:", r.get("id"), "group:", r.get("group_id"), "family:", r.get("family"),
          "lang:", r.get("language"), "view:", r.get("view"))
    print("prompt excerpt:", str(r.get("prompt"))[:400])
    print("world excerpt:", str(r.get("world"))[:300])
    print("gold excerpt:", str(r.get("gold_response"))[:300])

print("\nNAMES count:", len(NAMES))
print("first NAMES:", NAMES[:8])
print("last NAMES:", NAMES[-8:])

cfg = CONFIG
if isinstance(cfg, dict):
    print("\nCONFIG keys:", list(cfg.keys()))
    print("CONFIG sample:", {k: cfg[k] for k in list(cfg)[:12]})
else:
    print("\nCONFIG type:", type(cfg), str(cfg)[:500])
```