```python
import json, collections
file="$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
by_lang=collections.Counter(); examples={}
with open(file) as f:
    for line in f:
        obj=json.loads(line)
        if not obj["correct"]:
            lang=obj["language"]; by_lang[lang]+=1
            if lang not in examples: examples[lang]=obj
print("by lang:", dict(by_lang))
for lang,ex in sorted(examples.items())[:3]:
    print(lang, ex["view"], ex["failure"], ex["response"][:120])
```