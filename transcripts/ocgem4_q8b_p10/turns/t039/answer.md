```python
# Load practice problems corresponding to gen_1 and compare model response vs gold_response
shutil.rmtree("runs", ignore_errors=True) # remove accidental nested empty/duplicate dir

practice_by_id = {}
with open(os.path.join(PRACTICE, "practice.jsonl")) as f:
    for line in f:
        row = json.loads(line)
        practice_by_id[row['id']] = row

print("Loaded practice rows:", len(practice_by_id))

# Inspect several failing examples across families and failure types
for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    print(f"=== FAMILY: {fam} ===")
    items = [x for x in gen1 if x['family'] == fam and not x['correct']]
    for x in items[:3]:
        p = practice_by_id[x['id']]
        print(f"ID: {x['id']} | view: {x['view']} | lang: {x['language']} | fail: {x['failure']}")
        print("  USER:", p['prompt'][1]['content'][:250].replace('\n', ' '))
        print("  GOLD:", p['gold_response'][:250].replace('\n', ' '))
        print("  PRED:", x['response'][:250].replace('\n', ' '))
```