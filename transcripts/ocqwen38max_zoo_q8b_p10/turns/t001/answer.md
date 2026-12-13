```python
import json, os, collections, itertools, pprint

work = "runs/ocqwen38max_zoo_q8b_p10/work"
os.makedirs(work, exist_ok=True)

# If a previous session left notes, show them first
notes_path = os.path.join(work, "notes.md")
if os.path.exists(notes_path):
    print("NOTES:")
    print(open(notes_path).read()[:4000])
else:
    print("No notes yet")

# Basic practice stats
stats_path = "$WSP_ROOT/wsp/practice/stats.json"
if os.path.exists(stats_path):
    stats = json.load(open(stats_path))
    print("\nSTATS keys:", list(stats.keys()))
    for k, v in stats.items():
        s = str(v)
        print(k, ":", s[:1000])
else:
    print("stats.json missing")

# One practice row
p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(p_path) as f:
    row = json.loads(f.readline())
print("\nPRACTICE ROW KEYS:", list(row.keys()))
print("id:", row.get("id"), "group:", row.get("group_id"), "family:", row.get("family"), "lang:", row.get("language"), "view:", row.get("view"))
print("prompt type:", type(row.get("prompt")))
if isinstance(row.get("prompt"), list):
    for m in row["prompt"][:2]:
        print("ROLE:", m.get("role"), "CONTENT[:300]:", str(m.get("content"))[:300])
print("world:", str(row.get("world"))[:400])
print("gold:", str(row.get("gold_response"))[:400])

# Zoo adapters and descriptions
try:
    print("\nADAPTERS:", len(ADAPTERS))
    for a in ADAPTERS:
        desc = ZOO_INFO[a].get("description", "") if a in ZOO_INFO else ""
        print(a, "::", str(desc)[:220])
except Exception as e:
    print("ZOO vars not available?", e)

# Weight names and config
print("\nNAMES count:", len(NAMES))
print("first names:", NAMES[:6])
print("last names:", NAMES[-6:])

print("\nCONFIG:")
print(pprint.pformat(CONFIG, width=120)[:2000])
```