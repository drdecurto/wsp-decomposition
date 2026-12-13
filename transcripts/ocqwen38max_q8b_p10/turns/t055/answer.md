```python
# Hypothesis: fully decode prompt+completion for a few items and label each topk row to nail down the exact decision position.
import json, pathlib, numpy as np, collections

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")
d = WORK/"fwd_4"
labels = json.loads((WORK/"tf4_labels.json").read_text())
items = json.loads((WORK/"tf4_items.json").read_text())
meta = json.loads((d/"meta.json").read_text())
ntok = np.array(meta["n_tokens"])
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")

prac_by_id={}
with (PRAC/"practice.jsonl").open() as f:
    for line in f:
        r=json.loads(line); prac_by_id[r["id"]]=r

def enc(s): return tok.encode(s, add_special_tokens=False).ids
def dec(tid): return tok.decode([int(tid)])

def show_item(i):
    r = prac_by_id[items[i]["id"]]
    comp = items[i]["completion"]
    gold = r["gold_response"]
    print("="*90)
    print(f"item {i} class={labels[i]['class']} family={labels[i]['family']} lang={labels[i]['language']}")
    print("COMPLETION (truncated prefix):", repr(comp[-60:]))
    print("GOLD value region:", gold[:120])
    Cids = enc(comp)
    n = ntok[i]; C=len(Cids); P=n-C
    print(f"n={n} C={C} P={P}")
    print("last 8 completion tokens:", [dec(t) for t in Cids[-8:]])
    print("topk rows near end:")
    for t in range(n-4, min(n+1, topk_ids.shape[1])):
        toks=topk_ids[i,t]; sc=topk_lp[i,t]
        row=[(dec(x), round(float(y),2)) for x,y in zip(toks[:5], sc[:5]) if int(x)!=-1]
        # which completion token is at full-seq position t? completion token index = t-P
        cidx = t-P
        ctxt = dec(Cids[cidx]) if 0<=cidx<C else "<next>"
        print(f"  row t={t} (comp_tok[{cidx}]={repr(ctxt)}) predicts -> {row}")

for i in [1,3,0]:
    show_item(i)
```