```python
# Inspect tokenizer.json for chat template and prompt structure to compute exact token offsets.
import json, os, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
tj = json.load(open("$WSP_ROOT/models/Qwen3-8B/tokenizer.json"))
print("tokenizer keys:", list(tj.keys()))
if "chat_template" in tj:
    print("chat_template head:", tj["chat_template"][:600])
# also added_tokens maybe
if "added_tokens" in tj:
    print("added tokens sample:", tj["added_tokens"][:5])
# load one practice row prompt
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    row = json.loads(f.readline())
print("row keys:", row.keys())
print("prompt type:", type(row["prompt"]), len(row["prompt"]))
for m in row["prompt"]:
    print(m["role"], m["content"][:200].replace("\n"," "))
```