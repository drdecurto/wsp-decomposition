```python
# Hypothesis: extra closing brace at high strength comes from training/gold format; inspect practice prompt/gold for JSON fencing or braces.
import json, os, collections
os.chdir("$WSP_ROOT/wsp")
prac_path="$WSP_ROOT/wsp/practice/practice.jsonl"

# Load a few rows and examine prompt messages and gold_response
rows=[]
with open(prac_path) as f:
    for line in f:
        rows.append(json.loads(line))
        if len(rows)>=5: break

for r in rows[:2]:
    print("ID", r["id"], r["language"], r["view"], r["family"])
    print("prompt type:", type(r["prompt"]), len(r["prompt"]))
    for m in r["prompt"]:
        print("  role", m["role"], "content[:200]:", repr(m["content"][:200]))
    print("gold_response:", repr(r["gold_response"][:300]))
    print("world:", str(r["world"])[:200])
    print()

# Statistics of gold_response format
brace_counter=collections.Counter()
fenced=0; valid=0; n=0
with open(prac_path) as f:
    for line in f:
        r=json.loads(line)
        g=r["gold_response"]
        n+=1
        if g.startswith("```"): fenced+=1
        try:
            obj=json.loads(g); valid+=1
        except Exception:
            pass
        brace_counter[g.count("{")]+=1
        if n>=2000: break
print("first",n,"gold: fenced",fenced,"valid_json",valid,"open_brace_count dist",dict(sorted(brace_counter.items())[:8]))

# check a boundary gold
with open(prac_path) as f:
    for line in f:
        r=json.loads(line)
        if r["view"]=="boundary":
            print("\nboundary gold:", repr(r["gold_response"][:400]))
            print("user content tail:", repr(r["prompt"][-1]["content"][-300:]))
            break
```