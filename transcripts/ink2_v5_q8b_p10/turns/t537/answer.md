```python
import json, os
from fractions import Fraction
wd = os.getcwd()
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d

def parse_rat(s):
    s = str(s).strip().replace(' ', '')
    try:
        return Fraction(s)
    except Exception:
        try:
            f = float(s)
            return Fraction(f).limit_denominator(10**6)
        except Exception:
            return None

# For each failure, check status/facts/answer match separately
import collections
stats = collections.Counter()
fact_diffs = collections.Counter()
wf_answer_ok = []
ws_details = []
for r in rows:
    d = practice[r['id']]
    try:
        resp = json.loads(r['response'])
        gold = json.loads(d['gold_response'])
    except Exception:
        stats['unparseable'] += 1
        continue
    status_ok = resp.get('status') == gold.get('status')
    # answer compare
    ga, ra = gold.get('answer', {}), resp.get('answer', {})
    if set(ga.keys()) != set(ra.keys()):
        ans_ok = False
    else:
        ans_ok = all(parse_rat(ra.get(k)) == parse_rat(v) for k, v in ga.items())
    facts_ok = resp.get('facts') == gold.get('facts')
    # facts compare as dicts (string equality per key)
    if not facts_ok:
        gf, rf = gold.get('facts', {}), resp.get('facts', {})
        for k in set(gf) | set(rf):
            if gf.get(k) != rf.get(k):
                fact_diffs[(k, str(rf.get(k))[:20], str(gf.get(k))[:20])] += 1
    stats[('status_ok' if status_ok else 'status_bad', 'ans_ok' if ans_ok else 'ans_bad', 'facts_ok' if facts_ok else 'facts_bad')] += 1
    if not facts_ok and ans_ok and status_ok:
        wf_answer_ok.append((r['id'], r['family'], r['view']))
    if not status_ok:
        ws_details.append((r['id'], r['family'], r['view'], r['expected_status'], resp.get('status'), ans_ok, facts_ok))
print(json.dumps({str(k): v for k, v in stats.items()}, indent=0))
print('wrong facts but answer+status ok:', len(wf_answer_ok))
print(collections.Counter(f for _, f, _ in wf_answer_ok))
print('wrong status details:')
for x in ws_details:
    print(x)
```