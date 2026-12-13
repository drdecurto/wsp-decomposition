```python
# Hypothesis: inspect model tokenizer/config/chat template and tokenize a sample item to understand fwd_4 position alignment.
import pathlib, json, os, collections

MODEL = pathlib.Path("$WSP_ROOT/models/Qwen3-8B")
print(sorted(MODEL.iterdir()))

# Read config.json
cfg = json.loads((MODEL/"config.json").read_text())
print("config keys", list(cfg.keys()))
for k in ["model_type","hidden_size","num_hidden_layers","num_attention_heads","num_key_value_heads","head_dim","tie_word_embeddings","max_position_embeddings","vocab_size"]:
    print(k, cfg.get(k))

# tokenizer_config if exists
for fname in ["tokenizer_config.json","chat_template.json","generation_config.json"]:
    p = MODEL/fname
    if p.exists():
        print("\n", fname, p.stat().st_size)
        txt = p.read_text()
        print(txt[:2000])

# Try tok attributes
print("\ntok type", type(tok))
print("tok vocab size", tok.get_vocab_size())
special = tok.get_special_tokens_mask if hasattr(tok,"get_special_tokens_mask") else None
print("added tokens sample", list(tok.get_added_tokens_decoder().items())[-20:] if hasattr(tok,"get_added_tokens_decoder") else None)
```