```python
# Look for the chat template and how the tool assembles tokens, to align decision positions.
import os, json, glob
base = "$WSP_ROOT/models/Qwen3-8B"
print("files:", os.listdir(base))
for fn in ["tokenizer_config.json","chat_template.json","generation_config.json"]:
    p = os.path.join(base, fn)
    if os.path.exists(p):
        print("\n=== "+fn+" ===")
        try:
            d = json.load(open(p))
            if "chat_template" in d:
                print(d["chat_template"])
            else:
                print(json.dumps(d)[:800])
        except Exception as e:
            print("err", e)
```