```python
# Hypothesis: choose compact teacher-forced items with gold completions containing '/' after numerator and 'null' for missing facts; save item file for a hidden-state pass.
import json, pathlib, collections, re

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")

# Load practice into dict by id? Need only selected maybe scan all.
prac_by_id={}
with (PRAC/"practice.jsonl").open() as f:
    for line in f:
        r=json.loads(line)
        prac_by_id[r["id"]]=r

# Candidate fraction items: rate/affine solved with gold '/' in answer, short gold_response, diag split if possible.
split = json.loads((WORK/"split.json").read_text())
diag_groups=set(split["diag"]); holdout_groups=set(split["holdout"])

frac_cands=[]
null_cands=[]
for r in prac_by_id.values():
    gold = json.loads(r["gold_response"])
    resp_len = len(tok.encode(r["gold_response"], add_special_tokens=False).ids)
    # fraction candidates: rate/affine, solved, answer contains '/'
    if r["family"] in ("rate","affine") and gold["status"]=="solved" and any('/' in str(v) for v in gold["answer"].values()):
        frac_cands.append((resp_len, r["group_id"] in diag_groups, r))
    # null candidates: boundary, facts has None, short
    if r["view"]=="boundary" and any(v is None for v in gold["facts"].values()):
        null_cands.append((resp_len, r["group_id"] in diag_groups, r))

frac_cands.sort(key=lambda x:(not x[1], x[0]))
null_cands.sort(key=lambda x:(not x[1], x[0]))

selected=[]
seen_groups=set()
for _,_,r in frac_cands:
    if r["group_id"] in seen_groups: continue
    selected.append(r); seen_groups.add(r["group_id"])
    if len(selected)>=2: break
for _,_,r in null_cands:
    if r["group_id"] in seen_groups: continue
    selected.append(r); seen_groups.add(r["group_id"])
    if len(selected)>=4: break

items=[]
for r in selected:
    items.append({"id": r["id"], "completion": "gold"})
    g=json.loads(r["gold_response"])
    comp_tokens = tok.encode(r["gold_response"], add_special_tokens=False).ids
    print(r["id"], r["family"], r["language"], r["view"], "comp_tokens", len(comp_tokens), "gold", r["gold_response"][:160])
    # detect target token ids in completion tail
    dec = [tok.decode([i]) for i in comp_tokens]
    print("  tokens excerpt:", dec[:30])

(WORK/"tf3_items.json").write_text(json.dumps(items, ensure_ascii=False))
print("\nsaved", len(items))
```