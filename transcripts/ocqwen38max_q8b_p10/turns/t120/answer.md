```python
# Generate final tf6 items (256 items) with corrected template; validate positions; save tf6_items.json/tf6_labels.json.
import os, json, random, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
split = json.load(open(os.path.join(work, "split.json")))
diag_set = set(split["diag"]); hold_set = set(split["holdout"])
rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))

def build_prefix(messages):
    out = ""
    if messages[0]["role"] == "system":
        out += "
</think>

```python
# Validate tf6 items: recompute lengths, ensure exact matches and all decision positions point at null or value tokens.
import os, json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
tf6_items = json.load(open(os.path.join(work, "tf6_items.json")))
tf6_labels = json.load(open(os.path.join(work, "tf6_labels.json")))
pr = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        pr[r["id"]] = r

def build_prefix(messages):
    out = ""
    if messages[0]["role"] == "system":
        out += "
</think>

```forward
{"type": "teacher_forced", "model": "original", "items_file": "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work/tf6_items.json", "return": {"token_logprobs": true, "topk": 20, "hidden_states": [36], "mlp_act": [31, 33, 34, 35], "pool": "all"}}
```