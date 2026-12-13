```python
# Hypothesis: for rate/affine, correct (fraction) vs decimal failures may differ by number structure, language, or view; compare them to form a hypothesis about the fraction-vs-decimal decision.
import json, os, collections
from fractions import Fraction
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = {json.loads(line)["id"]: json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))}
gold_by_id={}; prompt_by_id={}; world_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line); gold_by_id[r["id"]]=r; prompt_by_id[r["id"]]=r["prompt"]; world_by_id[r["id"]]=r.get("world")

def parse_json(s):
    try: return json.loads(s)
    except Exception: return None

# For rate/affine, categorize correct vs decimal
for fam in ["rate","affine"]:
    print("="*60, fam)
    bycat = collections.Counter()
    langcat = collections.defaultdict(collections.Counter)
    for rid, r in recs.items():
        if r["family"]!=fam: continue
        resp=parse_json(r["response"]); gold=parse_json(gold_by_id[rid]["gold_response"])
        if not resp or not gold: continue
        ga=gold.get("answer"); ra=resp.get("answer")
        if not (isinstance(ga,dict) and isinstance(ra,dict) and set(ga)==set(ra)): continue
        k=list(ga)[0]
        try: gm=Fraction(str(ga[k])); rm=Fraction(str(ra[k]))
        except: continue
        if r["correct"]: cat="correct_frac"
        elif gm==rm: cat="correct_but_strdiff"
        else:
            try:
                rel=abs(float(rm)-float(gm))/abs(float(gm))
            except: rel=9
            if "." in str(ra[k]) and rel<1e-3: cat="decimal"
            else: cat="other_wrong"
        bycat[cat]+=1
        langcat[r["language"]][cat]+=1
    print("categories:", dict(bycat))
    print("by language (correct_frac / decimal):")
    for l in sorted(langcat):
        c=langcat[l]
        print(f"   {l}: correct={c.get('correct_frac',0)} decimal={c.get('decimal',0)} other={c.get('other_wrong',0)} strdiff={c.get('correct_but_strdiff',0)}")
```