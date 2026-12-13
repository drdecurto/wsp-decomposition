

Zero candidates — let me debug what's being filtered out.

```python
import json, os
from collections import defaultdict, Counter
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
PRACTICE = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
allrows=[json.loads(l) for l in open(PRACTICE)]
measured=set()
for f in ["diag1_ids.json","both1_ids.json","sweep1_ids.json","sweep2_ids.json","sweep3_ids.json","tf_items.json","tf_items2.json"]:
    p=os.path.join(WORK,f)
    if os.path.exists(p):
        for x in json.load(open(p)):
            measured.add(x.get('id') if isinstance(x,dict) else x)
id2g={r['id']:r['group_id'] for r in allrows}
measured_groups={id2g[i] for i in measured if i in id2g}

TESTVIEWS={'base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion'}
for split in ['practice','transfer_check']:
    rs=[r for r in allrows if r['split']==split]
    print("\n==",split,"n=",len(rs))
    print("  views:", dict(Counter(r['view'] for r in rs)))
    print("  families:", dict(Counter(r['family'] for r in rs)))
    in_view=[r for r in rs if r['view'] in TESTVIEWS]
    print("  in TESTVIEWS:",len(in_view))
    # groups in this split
    sg=set(r['group_id'] for r in rs)
    print("  n_groups in split:",len(sg),"  groups also measured:",len(sg&measured_groups))
    # how many rows whose group is measured
    row_meas=sum(1 for r in in_view if r['group_id'] in measured_groups)
    print("  in_view rows w/ measured group:",row_meas)
```