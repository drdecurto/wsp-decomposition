```python
# Hypothesis: gen_6 and gen_8 paired outputs contain prior eval of edit variants; summarize them to know where we are.
import json, os, collections
work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'

def summarize_gen(path):
    rows = [json.loads(l) for l in open(path)]
    n = len(rows)
    ok = sum(r.get('correct', r.get('grade', {}).get('correct', False)) for r in rows)
    fails = collections.Counter()
    for r in rows:
        g = r.get('grade', {})
        if not r.get('correct', g.get('correct', False)):
            for k in ['invalid_json','wrong_schema','wrong_status','wrong_facts','wrong_answer','cut_at_max_tokens']:
                if g.get(k): fails[k]+=1
    return n, ok, dict(fails)

for tag in ['gen_6_original','gen_6_edited','gen_8_original','gen_8_edited']:
    p = os.path.join(work, tag + '.jsonl')
    if os.path.exists(p):
        print(tag, summarize_gen(p))
    else:
        print(tag, 'missing')
```