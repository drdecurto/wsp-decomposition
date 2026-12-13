On held-out groups the gain shrinks to +1.0 ± 1.1 points (18 wrong→right, 13 right→wrong), which is not significant. wrong_status went from 32 to 67 and invalid_json from 1 to 12. I'll read those new failures to see what the edit breaks.

```python
# hypothesis: edit's new wrong_status/invalid_json come from explanation-first outputs drifting (e.g. status chosen after wrong reasoning, or broken JSON)
def rd(f): return {x['id']:x for x in map(json.loads,open(f))}
o=rd('gen_9_original.jsonl'); e=rd('gen_9_edited.jsonl')
k=list(e)[0]; print({kk:(str(v)[:80]) for kk,v in e[k].items()})
```