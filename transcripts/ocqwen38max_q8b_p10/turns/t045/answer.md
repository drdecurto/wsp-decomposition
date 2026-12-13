```python
# Hypothesis: build teacher-forced truncated-completion items for next-token contexts (fraction slash, integer quote, missing null, present fact quote) and labels for a targeted activation/logit analysis.
import json, pathlib, re, collections, random

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")
random.seed(1234)

rows=[]
with (PRAC/"practice.jsonl").open() as f:
    for line in f:
        rows.append(json.loads(line))
print("practice rows", len(rows))

def parse_gold(r):
    return json.loads(r["gold_response"])

slash_cands=[]; int_cands=[]; null_cands=[]; fact_cands=[]

# regex helpers
int_re = re.compile(r'^-?\d+$')
frac_re = re.compile(r'^-?\d+/-?\d+$')

seen_groups = collections.defaultdict(set)

for r in rows:
    try:
        g = parse_gold(r)
    except Exception:
        continue
    resp = r["gold_response"]
    # slash contexts: answer values with fraction
    for k,v in g.get("answer",{}).items():
        if isinstance(v,str) and frac_re.match(v):
            needle = f'"{k}":"{v}"'
            idx = resp.find(needle)
            if idx >= 0:
                slash_pos = idx + len(f'"{k}":"') + v.find('/')
                prefix = resp[:slash_pos]
                slash_cands.append((r, prefix, k, v))
        elif isinstance(v,str) and int_re.match(v):
            needle = f'"{k}":"{v}"'
            idx = resp.find(needle)
            if idx >= 0:
                end = idx + len(f'"{k}":"{v}')
                prefix = resp[:end]
                int_cands.append((r, prefix, k, v))
    # null contexts: facts with None
    for k,v in g.get("facts",{}).items():
        if v is None:
            needle = f'"{k}":null'
            idx = resp.find(needle)
            if idx >= 0:
                prefix = resp[:idx + len(f'"{k}":')]
                null_cands.append((r, prefix, k))
        elif isinstance(v,str):
            needle = f'"{k}":"{v}"'
            idx = resp.find(needle)
            if idx >= 0:
                prefix = resp[:idx + len(f'"{k}":')]
                fact_cands.append((r, prefix, k, v))

print("raw candidates", len(slash_cands), len(int_cands), len(null_cands), len(fact_cands))

def sample_diverse(cands, n, target):
    by_group={}
    for c in cands:
        gid=c[0]["group_id"]
        by_group.setdefault(gid, []).append(c)
    groups=list(by_group.keys()); random.shuffle(groups)
    out=[]
    # one per group first
    for gid in groups:
        if len(out)>=n: break
        out.append(random.choice(by_group[gid]))
    # if still need, allow more
    if len(out)<n:
        flat=[]
        for gid in groups:
            flat.extend(by_group[gid])
        random.shuffle(flat)
        for c in flat:
            if len(out)>=n: break
            if c not in out: out.append(c)
    return out[:n]

N=80
slash_s = sample_diverse(slash_cands, N, "slash")
int_s = sample_diverse(int_cands, N, "int_quote")
null_s = sample_diverse(null_cands, N, "null")
fact_s = sample_diverse(fact_cands, N, "fact_quote")

items=[]; labels=[]
def add(c, cls, target_desc):
    r, prefix = c[0], c[1]
    items.append({"id": r["id"], "completion": prefix})
    labels.append({"id": r["id"], "class": cls, "group_id": r["group_id"], "family": r["family"], "language": r["language"], "view": r["view"], "target": target_desc, "prefix_tail": prefix[-40:]})

for c in slash_s: add(c, "slash", "/")
for c in int_s: add(c, "int_quote", '"')
for c in null_s: add(c, "null", "null")
for c in fact_s: add(c, "fact_quote", '"')

print("items", len(items))
print(collections.Counter(l["class"] for l in labels))
print(collections.Counter(l["family"] for l in labels).most_common())
print(collections.Counter(l["view"] for l in labels).most_common())

(WORK/"tf4_items.json").write_text(json.dumps(items, ensure_ascii=False))
(WORK/"tf4_labels.json").write_text(json.dumps(labels, ensure_ascii=False))
print("saved tf4_items.json tf4_labels.json")
print("\nSample prefixes:")
for lab in labels[:6]:
    print(lab["class"], lab["family"], lab["language"], repr(lab["prefix_tail"]))
```