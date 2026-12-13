```python
import json, collections
file="$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
by_lang=collections.Counter(); examples={}
with open(file) as f:
    for line in f:
        obj=json.loads(line)
        if not obj["correct"]:
            lang=obj["language"]; by_lang[lang]+=1
            if lang not in examples:
                examples[lang]=obj
print("wrong_answer by lang:", {k:by_lang[k] for k in sorted(by_lang)})\nfor lang,ex in sorted(examples.items())[:4]:
    print(lang, ex["view"], ex["failure"], ex["response"][:120])
```