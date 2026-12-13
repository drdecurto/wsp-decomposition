```python
# The edit folder is empty; attempt ONE tiny targeted edit: boost L0 MLP down_proj for 'reasoning' tokens? 
# Actually first check: is the 'wrong_answer' dominated by truncated decimals where the model rounds instead of exact fractions?
# Check how gold answers look vs model answers for a few cases
import json, os
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids: practice[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
aa = json.load(open('answer_analysis.json'))
trunc = set(aa['truncate'])
for r in rows:
    if r['id'] in trunc:
        p = practice[r['id']]
        gold = json.loads(p['gold_response'])
        import re
        m = re.search(r'\{.*\}', r['response'], re.S)
        mdl = json.loads(m.group(0))
        print(r['family'], '| gold', gold['answer'], '| model', mdl['answer'])
```