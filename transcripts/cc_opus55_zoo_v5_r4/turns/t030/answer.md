The `sweep` request rescales the saved edit: strength 1 is the edit as saved, 0 is the original, and the range is −4 to 4 with 2–5 values. That makes it a cheap way to test whether amplifying an edit helps.

Rather than amplify the crude edit #1, I'll build a better-targeted one first, using the seed finding:
- Each adapter's change mixes a seed-specific part (its random init) with a learned part shared across runs.
- Averaging across the four seed groups cancels the seed-specific noise and keeps the shared signal. I'll use all 13 adapters, mean-pooled within each seed group, with the groups weighted equally.
- The 8 edited tensors are the ones where this consensus change is largest relative to the weights. I also print how much the adapters agree on each one.

Then the edit is replaced: the old 8 are dropped and base + consensus change is saved on the new 8.

```python
import torch, collections
groups = {
 's42': ['v2_mined', 'v2_random', 'v2_no_counterfactual', 'v2_translated'],
 's1':  ['v2_mined_s1', 'v2_random_s1', 'v3_mined', 'v3_random', 'v4c_8b_s1'],
 's2':  ['v2_mined_s2', 'v2_random_s2', 'v4c_8b_s2'],
 's3':  ['v4c_8b_s3'],
}
names = adapter_tensors(ADAPTERS[0])
scores = []
for n in names:
    W = load_original(n).double(); wn = W.norm().item()
    gmeans, norms = [], []
    for g, ads in groups.items():
        ds = [adapter_delta(a, n).double() for a in ads]
        norms += [d.norm().item() for d in ds]
        gmeans.append(sum(ds) / len(ds))
    cons = sum(gmeans) / len(gmeans)
    agree = cons.norm().item() / (sum(norms) / len(norms))
    scores.append((cons.norm().item() / wn, agree, n))
scores.sort(reverse=True)
for s, ag, n in scores[:12]:
    print(f"{s:.5f} agree {ag:.3f}  {n}")
print("agreement range over all tensors:", round(min(x[1] for x in scores), 3), "-", round(max(x[1] for x in scores), 3))
top = [n for _, _, n in scores[:8]]
for n in list(edited()): drop_edit(n)
for n in top:
    W = load_original(n)
    cons = sum(sum(adapter_delta(a, n) for a in ads) / len(ads) for ads in groups.values()) / len(groups)
    save_edit(n, W + cons)
print("edited:", edited())
with open('notes.md', 'a') as fh:
    fh.write("- 8-tensor cap CONFIRMED (9th refused). sweep: 'strengths' 2..5 values in [-4,4], scales saved edit\n"
             "- base errors: decimals instead of rationals; energy divides by efficiency (x1.25); arithmetic slips; '?' instead of null for missing facts\n"
             f"- EDIT#2 = base + seed-group-balanced consensus delta (13 adapters) on top-8 rel-consensus tensors: {top}\n")
```