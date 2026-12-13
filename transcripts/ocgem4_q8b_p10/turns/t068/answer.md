```python
# Hypothesis: Analyze ALL failure modes in gen1 quantitatively:
# 1. Decimal vs fraction in `answer` (when exact value is right or close vs wrong)
# 2. Generating `answer` before `facts` and `explanation` (no chain of thought before answer!)
# 3. `wrong_facts` breakdown (why did 72 problems fail on `wrong_facts`?)
# 4. `wrong_status` breakdown (why did 33 problems fail on `wrong_status`?)
# Note: in the grader, what is the check order? Usually: invalid_json -> wrong_schema -> wrong_status -> wrong_facts -> wrong_answer!
# Let's verify how the grader checks responses!

# Let's check if we can inspect all 512 responses against gold_response.
from fractions import Fraction

def parse_rat(v):
    if isinstance(v, (int, float)):
        v = str(v)
    if not isinstance(v, str):
        return None
    v = v.strip()
    try:
        return Fraction(v)
    except:
        return None

# Check facts errors across ALL 512 responses (even those marked wrong_answer, do they have right facts?)
facts_mismatch_details = Counter()
for r in gen1:
    p = practice_by_id[r["id"]]
    gold = json.loads(p["gold_response"])
    try:
        pred = json.loads(r["response"])
    except:
        continue
    if r["failure"] == "wrong_facts":
        gf = gold["facts"]
        pf = pred.get("facts", {})
        facts_mismatch_details[(r["family"], r["view"], str(gf), str(pf))] += 1

print("Sample wrong_facts (top 20):")
for (fam, vw, gf, pf), cnt in facts_mismatch_details.most_common(20):
    print(f"  [{cnt}] {fam:8s} | {vw:16s} | GOLD: {gf} | PRED: {pf}")
```