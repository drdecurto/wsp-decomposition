```python
# Hypothesis: check tokenization of the response start and key tokens; build chat-template text manually
for s in ['{\n  "status"','{\n  "explanation"','{"answer"']:
    e=tok.encode(s,add_special_tokens=False); print([tok.id_to_token(i) for i in e.ids])
cfgdir='$WSP_ROOT/models/Qwen3-8B'; print(os.listdir(cfgdir))
```