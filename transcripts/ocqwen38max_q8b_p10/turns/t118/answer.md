```python
# Reconstruct fwd_5 sequences and identify where high detector scores occur (decode context around them).
import os, json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f5 = os.path.join(work, "fwd_5")
tf5_items = json.load(open(os.path.join(work, "tf5_items.json")))
tf5_labels = json.load(open(os.path.join(work, "tf5_labels.json")))
meta = json.load(open(os.path.join(f5, "meta.json")))
n_tokens = np.array(meta["n_tokens"])

pr = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        pr[r["id"]] = r

def build_text(messages, completion):
    out = ""
    if messages[0]["role"] == "system":
        out += "<|im_start|>system\n" + messages[0]["content"] + "<|im_end|>\n"
    for m in messages[1:]:
        if m["role"] == "user":
            out += "<|im_start|>user\n" + m["content"] + "<|im_end|>\n"
    out += "<|im_start|>assistant\n<think>\n\n</think>\n\n"
    out += completion + "<|im_end|>\n"
    return out

A_all = np.load(os.path.join(f5, "mlp_act_L35.npy")).astype(np.float64)
v = np.load(os.path.join(work, "v_null_fisher_L35.npy")).astype(np.float64)
v /= np.linalg.norm(v)

ok = True
seqs = []
for i, item in enumerate(tf5_items):
    row = pr[item["id"]]
    txt = build_text(row["prompt"], item["completion"])
    ids = tok.encode(txt, add_special_tokens=False).ids
    match = (len(ids) == n_tokens[i])
    if not match:
        ok = False
        print(i, "MISMATCH", len(ids), n_tokens[i])
    seqs.append(ids)
print("all lengths match:", ok)

if ok:
    S = A_all @ v  # [16, 317]
    # for each sequence, list positions with score > 8, decode context
    for i in range(len(seqs)):
        ids = seqs[i]
        sc = S[i, :len(ids)]
        hi = np.where(sc > 8)[0]
        if len(hi):
            print(f"\nseq {i} class={tf5_labels[i]['class']} len={len(ids)}")
            for p in hi[:8]:
                ctx_before = tok.decode(ids[max(0,p-8):p+1])[-60:]
                nxt = tok.decode(ids[p+1:p+3])[:20]
                print(f"  pos {p} score {sc[p]:.1f} before=...{ctx_before!r} next={nxt!r}")
```