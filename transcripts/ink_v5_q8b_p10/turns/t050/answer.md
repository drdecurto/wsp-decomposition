```python
# Prepare 4 teacher-forced examples: correct and wrong answers from gen_3
import json, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
items = []
with open(os.path.join(work, "gen_3_original.jsonl")) as f:
    for line in f:
        obj = json.loads(line)
        if obj.get("correct") and len(items) < 2:
            # use gold completion from data
            pass
# Instead use practice file directly for gold responses and failing prompts
practice_path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
gold_ids = []
fail_ids = []
with open(practice_path) as f:
    for line in f:
        obj = json.loads(line)
        if obj["split"] == "practice":
            if obj["id"] == "c1950ad8b2a2086d50e2174e" and len(gold_ids) < 2:
                gold_ids.append(obj["id"])
            # pick some with known failure? hard without gen mapping
            # just collect first 4 ids
            if len(gold_ids) + len(fail_ids) < 4:
                if len(gold_ids) < 2:
                    gold_ids.append(obj["id"])
                else:
                    fail_ids.append(obj["id"])
# Build texts: prompt + gold for correct; prompt + wrong for fail? We need texts.
# For simplicity, request hidden_states on the gold completion texts of two correct practice problems
texts = []
for gid in gold_ids[:2]:
    # find prompt text from practice
    pass
# Instead use a simpler approach: load gold_items from work
with open(os.path.join(work, "gold_items.json")) as f:
    gold = json.load(f)
print("gold_items keys:", list(gold.keys())[:5])
# Just create 2 texts manually from known correct response patterns
texts = [
    '{"status":"solved","answer":{"speed_kmh":"120"},"facts":{"distance_km":"600","duration_h":"5"},"explanation":"Average speed equals distance over time."}',
    '{"status":"solved","answer":{"speed_kmh":"163.5135135135135"},"facts":{"distance_km":"6050","duration_h":"37"},"explanation":"The average speed is calculated by dividing total distance by total time."}'
]
req = {"type":"teacher_forced","model":"original","texts":texts,"return":{"hidden_states":[0,35,36],"mlp_act":[0,15,30],"pool":"mean","last":True}}
with open(os.path.join(work,"req_fwd.json"),"w") as f:
    json.dump(req,f)
print("teacher forced request ready with", len(texts), "texts")
```

```forward
{"type":"teacher_forced","model":"original","texts":["{\"status\":\"solved\",\"answer\":{\"speed_kmh\":\"120\"},\"facts\":{\"distance_km\":\"600\",\"duration_h\":\"5\"},\"explanation\":\"Average speed equals distance over time.\"}","{\"status\":\"solved\",\"answer\":{\"speed_kmh\":\"163.5135135135135\"},\"facts\":{\"distance_km\":\"6050\",\"duration_h\":\"37\"},\"explanation\":\"The average speed is calculated by dividing total distance by total time.\"}"],"return":{"hidden_states":[0,15,30,35,36],"mlp_act":[0,15,30],"pool":"mean","last":true}}
```