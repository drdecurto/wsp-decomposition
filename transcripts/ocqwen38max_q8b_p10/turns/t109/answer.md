```python
# Build exact token sequences via the chat template to locate true decision positions (verify against tf5 dec=n-2).
import os, json
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"

# practice row for the first tf5 item
tf5_labels = json.load(open(os.path.join(work,"tf5_labels.json")))
tf5_items = json.load(open(os.path.join(work,"tf5_items.json")))
print("tf5 item0:", tf5_items[0])
print("tf5 label0:", {k:tf5_labels[0].get(k) for k in ['class','target','prefix_tail']})

# load practice rows into dict by id
pr = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        pr[r["id"]] = r
row = pr[tf5_items[0]["id"]]

def build_text(messages, completion, enable_thinking=False):
    # replicate the no-tools branch of the Qwen3 chat template
    out = ""
    if messages[0]["role"] == "system":
        out += "<|im_start|>system\n" + messages[0]["content"] + "<|im_end|>\n"
    for m in messages:
        if m["role"] == "user":
            out += "<|im_start|>user\n" + m["content"] + "<|im_end|>\n"
    # assistant
    out += "<|im_start|>assistant\n"
    if enable_thinking is False:
        out += "<think>\n\n</think>\n\n"
    out += completion
    out += "<|im_end|>\n"
    return out

comp = tf5_items[0]["completion"]
full = build_text(row["prompt"], comp, enable_thinking=False)
ids = tok.encode(full, add_special_tokens=False).ids
print("full n tokens:", len(ids), "(meta n=264)")
# find where completion ends
comp_ids = tok.encode(comp, add_special_tokens=False).ids
print("completion n tokens:", len(comp_ids), "completion tail:", [tok.decode([x]) for x in comp_ids[-4:]])
# The completion is preceded by the think block; find its last token index by searching
# Build prefix without completion tail: easier: build text up to just before completion
pre = build_text(row["prompt"], "", enable_thinking=False)
pre_ids = tok.encode(pre, add_special_tokens=False).ids
print("prefix-only n tokens:", len(pre_ids))
print("prefix tail:", [tok.decode([x]) for x in pre_ids[-4:]])
# decision position = index of last completion token = len(pre_ids)+len(comp_ids)-1
dec = len(pre_ids) + len(comp_ids) - 1
print("computed decision pos:", dec, "n-2:", len(ids)-2, "n-3:", len(ids)-3)
print("tokens at dec-2..dec+3:", [tok.decode([x]) for x in ids[max(0,dec-2):dec+4]])
```