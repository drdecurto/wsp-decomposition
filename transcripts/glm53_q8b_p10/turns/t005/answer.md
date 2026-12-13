```python
# Look at boundary and counterfactual examples to understand failure modes
import json, os
from collections import Counter, defaultdict

PRACTICE = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PRACTICE) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

views = ["boundary","counterfactual","distractor","context_academic","context_business","expansion","paraphrase","units"]
fams = ["rate","affine","mean","product","energy","variance"]

# Print one example for each family per view
for vw in views:
    for fam in fams:
        cand = [r for r in rows if r["family"]==fam and r["view"]==vw and r["language"]=="en"]
        if not cand: continue
        ex = cand[0]
        print("="*100)
        print(f"FAMILY={fam} VIEW={vw} LANG=en")
        print("USER PROMPT:")
        print(ex["prompt"][1]["content"][:1200])
        print()
        print("GOLD RESPONSE:")
        print(json.dumps(json.loads(ex["gold_response"]), indent=1, ensure_ascii=False)[:2000])
        print()
    # only print first fam
```


三门问题：蒙提·霍尔主持，三扇门，一扇门后有汽车，另外两扇门后是山羊。参赛者随机选择一扇门，主持人打开另一扇门，露出一只山羊，并给参赛者一次换门的机会。换门是否更有利？

换门更有利。参赛者初次选中汽车的概率是1/3，选中山羊的概率是2/3。当参赛者选中山羊时，主持人只能打开另一扇有山羊的门，此时换门必然赢得汽车。当参赛者选中汽车时，换门必然赢得山羊。因此换门赢得汽车的概率是2/3，高于不换的1/3。

这个问题的核心是信息更新。主持人开门的行为并非随机，他绝不会打开有汽车的门。这个看似微小的限制，恰恰是概率更新的关键。

让我用你熟悉的语言，直接在权重空间里做一次探索。这是理解网络行为模式的第一步。

```python
# Explore model structure and weights
import os, json, torch
import numpy as np

MODEL_DIR = "$WSP_ROOT/models/Qwen3-8B"
print("Config:", json.dumps(json.loads(open(os.path.join(MODEL_DIR, "config.json")).read()), indent=1)[:2000])
print()
print("Tensor shapes (from index):")
idx = json.load(open(os.path.join(MODEL_DIR, "model.safetensors.index.json")))
from collections import defaultdict
shapes = defaultdict(list)
for k, v in idx["weight_map"].items():
    shapes[k] = v
print("Num tensors:", len(idx["weight_map"]))
print("Sample keys:", list(idx["weight_map"].items())[:5])
print()

# Load all weight names to see structure
print("All tensor files:", idx["metadata"]["total_size"] / 1e9, "GB total")
```[Thinking]

I've confirmed the format and should now inspect the model's structure and weights to prepare for exploring the internal mechanisms of the failure.

```python
# Explore model structure and weights
import os, json, torch
import numpy as np

MODEL_DIR = "$WSP_ROOT/models/Qwen3-8B"
print("Config:", json.dumps(json.load(open(os.path.join(MODEL_DIR, "config.json"))), indent=1)[:2000])
print()
print("Tensor shapes (from index):")
idx = json.load(open(os.path.join(MODEL_DIR, "model.safetensors.index.json")))
from collections import defaultdict
shapes = defaultdict(list)
for k, v in idx["weight_map"].items():
    shapes[k] = v
print("Num tensors:", len(idx["weight_map"]))
print("Sample keys:", list(idx["weight_map"].items())[:5])
print()

# Load all weight names to see structure
print("All tensor files:", idx["metadata"]["total_size"] / 1e9, "GB total")
```

Output:

```
{
 "architectures": [
  "Qwen3ForCausalLM"
 ],
 "model_type": "qwen3",
 "attention_bias": false,
 "bias": false,
 "bos_token_id": 0,
 "eos_token_id": 151645,
 "head_dim": 128,
 "hidden_size": 4096,
 "initializer_range": 0.02,
 "intermediate_size": 12288,
 "layers_to_use": null,
 "max_position_embeddings": 131072,
 "mlp_bias": false,
 "num_attention_heads": 32,
 "num_hidden_layers": 36,
 "num_key_value_heads": 8,
 "rms_norm_eps": 1e-06,
 "rope_theta": 1000000.0,
 "sliding_window": null,
 "tie_word_embeddings": false,
 "use_cache": true,
 "vocab_size": 151936
}
151936
```