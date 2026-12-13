Let me analyze the generation results carefully to understand the failure modes.```python
# Analyze generation results carefully
import json, collections

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

failures = [r for r in gen_data if not r["correct"]]
print(f"Total: {len(gen_data)}, Failures: {len(failures)}")

fail_types = collections.Counter(r["failure"] for r in failures)
print(f"\nFailure types:")
for ft, count in sorted(fail_types.items(), key=lambda x: -x[1]):
    print(f"  {ft}: {count}")

# Look at wrong_answer failures - what's the pattern?
wrong_answer = [r for r in failures if r["failure"] == "wrong_answer"]
print(f"\n=== Wrong Answer Analysis ({len(wrong_answer)} cases) ===")

# Check: does the model output decimals instead of fractions strings?
decimal_count = 0
fraction_count = 0
other_count = 0

for r in wrong_answer:
    try:
        resp = json.loads(r["response"])
        ans = resp.get("answer", {})
        # Check format of answer values
        has_decimal = False
        has_fraction = False
        for v in ans.values():
            if isinstance(v, str):
                if "." in v:
                    has_decimal = True
                if "/" in v:
                    has_fraction = True
        if has_decimal:
            decimal_count += 1
        elif has_fraction:
            fraction_count += 1
        else:
            other_count += 1
    except:
        other_count += 1

print(f"Answer format in wrong_answer cases:")
print(f"  Contains decimal (.): {decimal_count}")
print(f"  Contains fraction (/): {fraction_count}")
print(f"  Other/parse error: {other_count}")

# Now let's look at a few wrong_answer cases in detail to see the pattern
print(f"\n=== Detailed wrong_answer examples ===")
for i, r in enumerate(wrong_answer[:10]):
    print(f"\n--- Example {i+1} ---")
    print(f"ID: {r['id']}")
    print(f"Family: {r['family']}, View: {r['view']}, Language: {r['language']}")
    print(f"Response: {r['response'][:500]}")
    print(f"Gold: {r.get('gold_response', 'N/A')[:500] if r.get('gold_response') else 'N/A'}")
```