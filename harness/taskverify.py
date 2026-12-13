# Task-dispatching verifier: rows with kind == "mgsm" use a strict final-answer check; everything else uses contrastforge.verify.
import re, os, sys
sys.path.insert(0, os.path.expanduser("~/probeforge/src"))
from contrastforge.verify import verify as cf_verify
NUM = re.compile(r"-?\d[\d,.\s]*")
def parse_number(s):
    s = s.strip().rstrip(".").replace(" ", " ").replace(" ", "")
    m = re.match(r"^-?\d+(?:[.,]\d+)*$", s)
    if not m: return None
    t = s
    if re.match(r"^-?\d{1,3}([,.]\d{3})+$", t): t = re.sub(r"[,.]", "", t)       # thousands separators
    else: t = t.replace(",", ".")
    try: return float(t)
    except ValueError: return None
def mgsm_check(row, response):
    """strict: the last line that starts with 'Answer:' must hold exactly one number equal to the gold answer"""
    gold = float(row["answer_number"])
    lines = [l.strip() for l in (response or "").strip().splitlines() if l.strip()]
    ans = [l for l in lines if l.startswith("Answer:")]
    lenient_nums = NUM.findall(response or "")
    lenient = None
    for x in reversed(lenient_nums):
        v = parse_number(x)
        if v is not None: lenient = v; break
    out = {"lenient_correct": lenient is not None and abs(lenient - gold) < 1e-6}
    if not ans:
        return {**out, "correct": False, "reason": "no_answer_line", "answer_correct": False}
    body = ans[-1][len("Answer:"):].strip()
    v = parse_number(body)
    if v is None:
        return {**out, "correct": False, "reason": "unparsable_answer", "answer_correct": False}
    ok = abs(v - gold) < 1e-6
    return {**out, "correct": ok, "reason": None if ok else "wrong_answer", "answer_correct": ok}
def verify(row, response):
    if row.get("kind") == "mgsm": return mgsm_check(row, response)
    return cf_verify(row, response)
