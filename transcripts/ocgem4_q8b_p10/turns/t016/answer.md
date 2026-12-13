```python
# Hypothesis: Reload imports and data after compute job restart, and run the explanation analysis on gen_1.jsonl.
import json, os, re, random, shutil
from collections import Counter, defaultdict
from fractions import Fraction

practice_dir = "$WSP_ROOT/wsp/practice"
work_dir = "$WSP_ROOT/wsp/runs/ocgem4_q8b_p10/work"

problems = []
with open(os.path.join(practice_dir, "practice.jsonl")) as f:
    for line in f:
        problems.append(json.loads(line))
prob_by_id = {p["id"]: p for p in problems}

gen1 = []
with open(os.path.join(work_dir, "gen_1.jsonl")) as f:
    for line in f:
        gen1.append(json.loads(line))

start_tokens = Counter()
for r in gen1:
    ids = tok.encode(r["response"]).ids
    start_tokens[tuple(tok.id_to_token(i) for i in ids[:8])] += 1

print("Top 10 starting token sequences in gen_1:")
for seq, cnt in start_tokens.most_common(10):
    print(f"  {cnt:4d}: {seq}")

for fam in ["affine", "rate", "energy", "mean", "product", "variance"]:
    rows = [r for r in gen1 if r["family"] == fam and r["expected_status"] == "solved"]
    exact_frac_in_exp = 0
    for r in rows:
        p = prob_by_id[r["id"]]
        gold = json.loads(p["gold_response"])
        try:
            pred = json.loads(r["response"])
            exp = str(pred.get("explanation", ""))
        except Exception:
            exp = r["response"]
        all_found = True
        for k, gv in gold["answer"].items():
            gf = Fraction(gv)
            found = False
            for m in re.findall(r"(-?\d+)\s*/\s*(\d+)", exp):
                if int(m[1]) != 0 and Fraction(int(m[0]), int(m[1])) == gf:
                    found = True
            for m in re.findall(r"(?<![/\.\d])(-?\d+)(?![/\.\d])", exp):
                if Fraction(int(m), 1) == gf:
                    found = True
            if not found:
                all_found = False
        if all_found:
            exact_frac_in_exp += 1
    print(f"Family {fam:10s} (solved={len(rows):2d}): currently correct={sum(1 for r in rows if r['correct']):2d}, exact gold rational already appears in explanation={exact_frac_in_exp:2d}")
```