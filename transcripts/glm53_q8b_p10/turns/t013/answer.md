Let me look at examples in different languages and views to understand the structure.I now understand the data structure. I'll examine different languages and views.I now understand the structure. Let me examine different languages and views to understand the task better.```python
# Look at examples in different languages to understand multilingual structure
import json
from collections import Counter

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

# Print one example for each language (base view)
for lang in ["en", "es", "ar", "zh-cn"]:
    cand = [r for r in rows if r["language"]==lang and r["view"]=="base"]
    if not cand: continue
    ex = cand[0]
    print("="*100)
    print(f"LANG={lang} FAMILY={ex['family']} VIEW={ex['view']}")
    print("PROMPT:")
    print(json.dumps(ex["prompt"], indent=1, ensure_ascii=False)[:2000])
    print()
    print("GOLD RESPONSE:")
    print(json.dumps(json.loads(ex["gold_response"]), indent=1, ensure_ascii=False)[:2000])
    print()
```I now have the key facts. Let me examine different views/languages and importantly look at the split field (train vs validation) to set up a clean evaluation.I now understand the data structure well. Let me look at the split field and set up my evaluation sample.Now let me look at examples across languages and views.Let me look at the examples more carefully to understand the prompt structure.```python
# Check the split field and set up my evaluation sample
import json
from collections import Counter

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

print("split values:", Counter(r["split"] for r in rows))
print("source values:", Counter(r["source"] for r in rows))
print("kind values:", Counter(r["kind"] for r in rows))
print()

# Check relationship between group_id and view/language
ex_g = Counter()
for r in rows:
    ex_g[(r["group_id"], r["view"])] += 1
print("group_id x view count sample:", list(ex_g.items())[:5])
print()

# How many unique problems per view?
for v in ["base","boundary","paraphrase","counterfactual"]:
    problems = [r for r in rows if r["view"]==v]
    print(f"view={v}: {len(problems)} rows, {len(set(r['group_id'] for r in problems))} groups")
```