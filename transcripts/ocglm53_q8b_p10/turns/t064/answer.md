```python
# fwd_2 (794 texts) doesn't match tf1_items as I built them. Read the full notes.md (the earlier
# sections describe the design of fwd_2) and inspect tf1_items' tags/completions.
import json, collections, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('='*30, 'notes.md (full)', '='*30)
print(open(W+'/notes.md').read())
t1=json.load(open(W+'/tf1_items.json'))
print('='*30, 'tf1_items.json', '='*30)
print('n', len(t1))
tags=collections.Counter(it.get('tag') for it in t1)
print('tags:', tags.most_common(12))
for it in t1[:3]: print(' ', {k:str(v)[:100] for k,v in it.items()})
# show a few literal completions
lit=[it for it in t1 if it.get('completion')!='gold']
print('literal examples:')
for it in lit[:6]: print('  tag', it.get('tag'), '| completion:', repr(str(it['completion'])[:150]))
```

**Output.** notes.md (full): 
```
# notes
## data
6 fams (affine,energy,mean,product,rate,variance), 13 langs, 9 views (8 test + units). 200 groups (80 heldout,120 dev). Gold expl = short fixed string. statuses: solved 19071 / needs_clarif 1729 / infeasible 442 / unbounded 429 (all non-solved in boundary view).
## pass1
512-row stratified sample saved pass1_ids.json
```
Only that. So notes.md was never expanded (past-me lost the kernel twice). tf1_items.json: n=794, tags: 'gold|True|<id>' pattern... printed tags Counter top: `('gold|True|57c...', 1)` etc — the tags are unique per item (id embedded). First 3 items all completion 'gold' with tags 'gold|True|<id>'. Literal examples show completions like `{\n  "status": "solved",\n  "answer": {\n    "x": "8` with tags like 'dec...|...'. Hmm — output truncated in handoff. Key: notes.md contains nothing about fwd_2. I'm flying blind on what fwd_2's texts were. But: tf1_items has exactly 794 entries and fwd_2 ran 794 texts — the match must be tf1_items in file order, but my token-length reconstruction fails. Why? Maybe the completion for 'gold' items isn't gold_response but something else, or the think-block variant differs, or the texts were passed as raw 'texts' (not items). Let me look at literal completion samples and try to match lengths for the first few n_tokens values (223, 201, 197, 288...) against candidate texts. First text n_tokens=223: a gold completion for a solved problem is ~100-200 tokens of JSON; prompt ~80-150 tokens. 223 is plausible for prompt+gold. Let me brute-force: for each of the first 20 tf1 items and each variant (gold, literal, prompt-only), compute lengths and see which equals 223.