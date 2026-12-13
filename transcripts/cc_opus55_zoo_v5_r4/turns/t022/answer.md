Forward requests take practice ids (`problems`) or a JSON file of ids (`problems_file`), not raw prompts. One problem per pass would waste the budget, so this cell writes a stratified sample to `probe_ids.json`: 2 problems for each family and view, seed 0, covering all statuses. The next forward pass can then run on it.

```python
import json, random, collections
rows = [json.loads(l) for l in open(f'{PRACTICE}/practice.jsonl')]
random.seed(0)
by = collections.defaultdict(list)
for r in rows: by[(r['family'], r['view'])].append(r)
ids = []
for k in sorted(by):
    ids += [r['id'] for r in random.sample(by[k], min(2, len(by[k])))]
json.dump(ids, open('probe_ids.json', 'w'))
st = collections.Counter(json.loads(r['gold_response'])['status'] for r in rows if r['id'] in set(ids))
print(len(ids), "ids; gold statuses:", dict(st))
print("languages:", collections.Counter(r['language'] for r in rows if r['id'] in set(ids)).most_common(8))
with open('notes.md', 'a') as fh:
    fh.write("- forward block: JSON with type in {generate, teacher_forced, sweep} + problems=[ids] or problems_file; _MAXT=8 tensors?, _MODE='' (not deletion-only)\n"
             "- probe_ids.json: 2 per (family,view), seed 0\n")
```