The base model gets **24.3%** (±3.5) on this sample. Edit #1 is effectively a no-op, as expected: +0.7 points (±0.7), from 1 problem flipping wrong→right.

The main failure is **wrong_answer: 80 of 112 failures**, ahead of wrong_facts (16), wrong_status (13) and truncation (3).

Before designing a stronger edit I need to see what kind of wrong answer dominates: arithmetic errors, non-exact numbers such as decimals instead of rationals, formatting problems, or wrong setups. This cell reads the base model's generations:

```python
import json, collections
G1 = [json.loads(l) for l in open('gen_1_original.jsonl')]
print("keys:", list(G1[0].keys()))
rows = {r['id']: r for r in (json.loads(l) for l in open(f'{PRACTICE}/practice.jsonl'))}
wa = [g for g in G1 if g.get('failure', g.get('reason')) == 'wrong_answer' or 'wrong_answer' in json.dumps(g)[:2000]]
print("wrong_answer rows found:", len(wa))
fam = collections.Counter(rows[g['id']]['family'] for g in G1 if g.get('correct') is False or g in wa)
print("failures by family:", fam, "| correct by family:", collections.Counter(rows[g['id']]['family'] for g in G1 if g.get('correct')))
for g in wa[:5]:
    gold = json.loads(rows[g['id']]['gold_response'])
    out = {k: v for k, v in g.items() if k not in ('prompt',)}
    print("----", rows[g['id']]['family'], rows[g['id']]['view'], "| gold answer:", gold['answer'])
    print(json.dumps(out, ensure_ascii=False)[:900])
with open('notes.md', 'a') as fh:
    fh.write("- PASS1 (gen, probe_ids 148): original acc 0.243; edit#1 (v3_mined top-8) 0.250, paired +0.007±0.007 (1 flip) -> negligible\n"
             "  failures: wrong_answer 80, wrong_facts 16, wrong_status 13, cut 3\n")
```