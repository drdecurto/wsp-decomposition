```python
# Hypothesis: the 26 double-brace invalid responses at strength 3 have a common structure; inspect several full responses and finish reasons to understand the extra brace.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_8_s3.jsonl") if l.strip()]
bad=[r for r in rows if r.get("failure")=="invalid_json"]
fin=collections.Counter(r.get("finish_reason") for r in bad)
print("finish_reasons:", fin)
# show three full but truncated
for r in bad[:3]:
    print("="*80)
    print(r["language"], r["view"], r["family"], "len", r["completion_tokens"])
    t=r["response"]
    print("FULL:", t[:600].replace("\n","\\n"))
    print("TAIL:", t[-100:].replace("\n","\\n"))
# count occurrences of '}}}' pattern exactly at end, and whether there is a newline before extra brace
pats=collections.Counter()
for r in bad:
    t=r["response"].rstrip("\n ")
    if t.endswith("}}}"): pats["}}}"]+=1
    elif t.endswith("}}"): pats["}}"]+=1
    else: pats["other"]+=1
print(pats)
```