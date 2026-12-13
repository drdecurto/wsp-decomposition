

The mined direction is a genuine competence nudge (+0.6 nats on the gold answer) but it's already at full‑LoRA strength (a=1 ≈ the full mined adapter's per‑tensor relL2 0.0053) and gives ≈0 on generation. So the answer‑segment nudge isn't converting into greedy flips — I need to see the *actual* failure to pick the right, higher‑leverage lever. Let me read concrete failing examples and classify the wrong_answer bucket (format vs value) on the current 440‑problem run.

```python
import os, json, numpy as np, torch
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def load(n): return [json.loads(l) for l in open(os.path.join(WORK,n))]
O={r['id']:r for r in load('gen_2_original.jsonl')}
E={r['id']:r for r in load('gen_2_edited.jsonl')}
ids=[i for i in O if i in E]
# get gold for ids
import pickle
gold = pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
print("gold type", type(gold).__name__, len(gold))
# show 4 wrong_answer examples: model resp vs gold
wa=[i for i in ids if O[i]['failure']=='wrong_answer']
print("n wrong_answer", len(wa))
for i in wa[:4]:
    print("\n-----", i, O[i]['family'], O[i]['view'], O[i]['language'], "-----")
    print("GOLD:", json.dumps(gold[i])[:300])
    print("MODEL:", O[i]['response'][:300].replace("\n"," "))
```