```python
# Hypothesis: build a 16-item teacher-forced pass with pool="all" to get per-token hidden/MLP activations and nail down decision positions offline.
import json, pathlib, numpy as np, collections

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d = WORK/"fwd_4"
labels = json.loads((WORK/"tf4_labels.json").read_text())
items = json.loads((WORK/"tf4_items.json").read_text())
meta = json.loads((d/"meta.json").read_text())
ntok = np.array(meta["n_tokens"])
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
lp = np.load(d/"token_logprobs.npy")

def dec(tid): return tok.decode([int(tid)])

# decision row = n-2 (second to last). Compute logprob of target token at decision for each item.
tgt_ids = {"/":14, ".":13, "null":2921, '"':1}
records=[]
for i,lab in enumerate(labels):
    n = int(ntok[i]); dec_row = n-2
    cls=lab["class"]
    # find logprob of a representative target in the decision row topk, plus top token
    row_ids = topk_ids[i,dec_row]; row_lp = topk_lp[i,dec_row]
    top_tok = dec(row_ids[0]) if int(row_ids[0])!=-1 else None
    top_lp = float(row_lp[0])
    # slash: want '/'; int_quote/fact_quote: want '"'; null: want 'null'
    want = "/" if cls=="slash" else ("null" if cls=="null" else '"')
    wid = tgt_ids.get(want)
    wpos = np.where(row_ids==wid)[0]
    wlp = float(row_lp[wpos[0]]) if len(wpos) else None
    records.append({"idx":i,"class":cls,"family":lab["family"],"lang":lab["language"],"view":lab["view"],
                    "n":n,"top_tok":top_tok,"top_lp":round(top_lp,3),"want":want,"want_lp":(round(wlp,3) if wlp is not None else None)})

# summarize slash errors
slash_err = [r for r in records if r["class"]=="slash" and r["top_tok"]!="/"]
slash_ok  = [r for r in records if r["class"]=="slash" and r["top_tok"]=="/"]
null_err  = [r for r in records if r["class"]=="null" and r["top_tok"] not in ("null"," null")]
print("slash total", len(slash_err)+len(slash_ok), "err", len(slash_err))
print("null total", sum(1 for r in records if r['class']=='null'), "err", len(null_err))
print("\nSample slash errors:")
for r in slash_err[:6]:
    print(" ", r["idx"], r["family"], r["lang"], "top", r["top_tok"], r["top_lp"], "want_lp", r["want_lp"])

# Select 16 items: 4 slash(err), 2 slash(ok), 4 null, 3 int_quote, 3 fact_quote
sel=[]
sel += [r["idx"] for r in slash_err[:4]]
sel += [r["idx"] for r in slash_ok[:2]]
sel += [r["idx"] for r in null_err[:4]] if len(null_err)>=4 else [r["idx"] for r in records if r["class"]=="null"][:4]
sel += [r["idx"] for r in records if r["class"]=="int_quote"][:3]
sel += [r["idx"] for r in records if r["class"]=="fact_quote"][:3]
sel = sel[:16]
print("\nselected indices:", sel)
print("selected classes:", [records[i]['class'] for i in sel])

new_items=[]; new_labels=[]
for i in sel:
    new_items.append(items[i])
    lab=dict(labels[i]); lab["orig_idx"]=int(i); lab["decision_row"]=int(ntok[i]-2)
    new_labels.append(lab)

(WORK/"tf5_items.json").write_text(json.dumps(new_items, ensure_ascii=False))
(WORK/"tf5_labels.json").write_text(json.dumps(new_labels, ensure_ascii=False))
print("saved tf5_items.json", len(new_items))
for l in new_labels:
    print(" ", l["class"], l["family"], l["language"], "decision_row", l["decision_row"], "tail", repr(l["prefix_tail"][-30:]))
```