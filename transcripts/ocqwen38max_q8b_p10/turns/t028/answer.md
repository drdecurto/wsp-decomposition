```python
# Hypothesis: compare system+user prompt wording across languages (zh-cn fraction vs de decimal) to understand why format differs; inspect full chat.
import json, os
practice = "$WSP_ROOT/wsp/practice"
rows=[]
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        rows.append(json.loads(line))

# find a zh-cn and a de rate base problem
def find(fam, lang, view="base"):
    for r in rows:
        if r["family"]==fam and r["language"]==lang and r["view"]==view:
            return r
    return None

for lang in ["zh-cn","zh-tw","de","ru","en"]:
    r = find("rate", lang, "base")
    if not r: continue
    print("="*70, lang)
    for m in r["prompt"]:
        print(f"[{m['role']}]:", m["content"][:600])
    print("GOLD:", r["gold_response"][:200])
```