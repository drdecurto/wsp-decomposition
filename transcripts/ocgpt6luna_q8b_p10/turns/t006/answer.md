```python
# Hypothesis: inspecting representative wrong-answer, wrong-facts, and wrong-status outputs will show which failure mechanism is most actionable.
import json, collections, os

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
gen_path = "$WSP_ROOT/wsp/runs/ocgpt6luna_q8b_p10/work/gen_1.jsonl"
practice = {r["id"]: r for r in map(json.loads, open(practice_path))}
generated = [json.loads(line) for line in open(gen_path)]
print("generation row keys:", list(generated[0]))
for key in ("failure", "failure_type", "error", "grade", "correct"):
    if key in generated[0]:
        print(key, collections.Counter(str(r.get(key)) for r in generated))
for row in generated:
    category = row.get("failure_type", row.get("failure", row.get("error", "")))
    if category not in ("wrong_answer", "wrong_facts", "wrong_status"):
        continue
    source = practice.get(row.get("id"), {})
    output = next((row[k] for k in ("response", "completion", "output", "generated", "text") if isinstance(row.get(k), str)), "")
    print("\nFAIL", category, "id", row.get("id"), "family/view/lang",
          source.get("family"), source.get("view"), source.get("language"))
    print("PROMPT:", str(source.get("prompt", ""))[:350])
    print("GOLD:", str(source.get("gold_response", ""))[:300])
    print("OUTPUT:", str(output)[:500])
    if sum(1 for _ in []) > 2:
        break
```