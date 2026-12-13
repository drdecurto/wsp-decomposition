```python
# Hypothesis: comparing gen_1 outputs to practice gold_response will show whether failures are mostly math errors, format errors, or boundary/facts handling.
import json, pathlib, collections, itertools, re, fractions, math

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")

# Load gen rows
gen = []
with (WORK/"gen_1.jsonl").open() as f:
    for line in f:
        gen.append(json.loads(line))

# Load practice only needed ids
ids = {r["id"] for r in gen}
practice = {}
with (PRAC/"practice.jsonl").open() as f:
    for line in f:
        row = json.loads(line)
        if row["id"] in ids:
            practice[row["id"]] = row
print("matched", len(practice), "of", len(ids))

def parse_json(s):
    if s is None: return None
    try: return json.loads(s)
    except Exception:
        # try minor repairs: trailing commas? not needed maybe
        return None

def normalize_value(v):
    # canonical string for comparison; numbers as Fraction if possible
    if isinstance(v, str):
        s = v.strip()
        # simple fraction or int
        try:
            if '/' in s:
                a,b = s.split('/')
                return str(fractions.Fraction(int(a), int(b)))
            if re.fullmatch(r"[-+]?\d+", s):
                return s
            if re.fullmatch(r"[-+]?\d*\.\d+([eE][-+]?\d+)?", s) or re.fullmatch(r"[-+]?\d+([eE][-+]?\d+)?", s):
                return str(fractions.Fraction(s))
        except Exception:
            pass
        return s
    if isinstance(v, bool): return str(v).lower()
    if isinstance(v, int): return str(v)
    if isinstance(v, float):
        try: return str(fractions.Fraction(v).limit_denominator(10**12))
        except: return repr(v)
    return str(v)

def compare_obj(gold, pred, path=""):
    diffs=[]
    if isinstance(gold, dict) and isinstance(pred, dict):
        keys = set(gold.keys()) | set(pred.keys())
        for k in sorted(keys):
            if k not in pred:
                diffs.append((path+"/"+k, "missing", normalize_value(gold[k]), None))
            elif k not in gold:
                diffs.append((path+"/"+k, "extra", None, normalize_value(pred[k])))
            else:
                diffs.extend(compare_obj(gold[k], pred[k], path+"/"+k))
    elif isinstance(gold, list) and isinstance(pred, list):
        if len(gold) != len(pred):
            diffs.append((path, "list_len", len(gold), len(pred)))
        else:
            for i,(a,b) in enumerate(zip(gold,pred)):
                diffs.extend(compare_obj(a,b,path+f"[{i}]"))
    else:
        g=normalize_value(gold); p=normalize_value(pred)
        if g != p:
            # try rational equivalence
            try:
                if fractions.Fraction(g) == fractions.Fraction(p):
                    return diffs
            except Exception:
                pass
            diffs.append((path, "value", g, p))
    return diffs

cats=collections.Counter()
ans_mismatch_keys=collections.Counter()
fact_mismatch_keys=collections.Counter()
status_conf=collections.Counter()
examples=[]
view_status_conf=collections.Counter()
family_fail=collections.Counter()
unparsable_pred=0

for r in gen:
    gold_row = practice.get(r["id"])
    if not gold_row: continue
    gold = parse_json(gold_row["gold_response"])
    pred = parse_json(r["response"])
    if pred is None:
        unparsable_pred += 1
        continue
    if gold is None: continue

    status_gold = gold.get("status")
    status_pred = pred.get("status")
    if status_gold != status_pred:
        cats["status"] += 1
        status_conf[(status_gold, status_pred)] += 1
        view_status_conf[(r["view"], status_gold, status_pred)] += 1

    # facts
    fdiffs = compare_obj(gold.get("facts",{}), pred.get("facts",{}), "facts")
    if fdiffs:
        cats["facts"] += 1
        for path, kind, gv, pv in fdiffs:
            fact_mismatch_keys[(path.split("[")[0], kind)] += 1

    # answer
    adiffs = compare_obj(gold.get("answer",{}), pred.get("answer",{}), "answer")
    if adiffs:
        cats["answer"] += 1
        for path, kind, gv, pv in adiffs:
            ans_mismatch_keys[(path.split("[")[0], kind)] += 1
        if len(examples) < 18 and r["failure"]=="wrong_answer":
            examples.append((r["family"], r["view"], r["language"], r["failure"], adiffs[:3], pred.get("answer"), gold.get("answer")))
    if not r["correct"]:
        family_fail[r["family"]] += 1

print("unparsable pred", unparsable_pred)
print("diff cats", dict(cats))
print("\nstatus confusion", dict(status_conf.most_common(15)))
print("\nview status confusion", dict(view_status_conf.most_common(15)))
print("\nanswer mismatch keys", dict(ans_mismatch_keys.most_common(20)))
print("\nfacts mismatch keys", dict(fact_mismatch_keys.most_common(20)))

print("\nExamples wrong_answer:")
for ex in examples:
    print("\n", ex[0], ex[1], ex[2], ex[3])
    print(" diffs:", ex[4])
    print(" pred:", str(ex[5])[:220])
    print(" gold:", str(ex[6])[:220])
```