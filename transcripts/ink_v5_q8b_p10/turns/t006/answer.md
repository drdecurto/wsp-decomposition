```python
import json, os
file = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
with open(file) as f:
    for i in range(10):
        line = f.readline()
        if not line: break
        obj = json.loads(line)
        # print short
        print(i, obj.get("id"), obj.get("accuracy"), obj.get("grade"))
        # show assistant text first 200 chars
        # Actually need to find assistant message? The file may have results; inspect fields
        print("keys:", list(obj.keys())[:10])
        if "texts" in obj:
            texts = obj["texts"]
            if texts:
                print("text len:", len(texts[0]), texts[0][:300])
        break
```