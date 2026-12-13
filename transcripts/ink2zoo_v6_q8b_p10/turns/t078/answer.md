```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
# check gold answer format vs model: look at a wrong_answer example with gold
import itertools
practice = {}
for line in open("$WSP_ROOT/wsp/practice_v2/practice.jsonl"):
    r = json.loads(line)
    practice[r["id"]] = r
    if len(practice) > 3000: break
```