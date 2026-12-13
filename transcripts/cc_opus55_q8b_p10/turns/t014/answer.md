```python
# Hypothesis: build contrastive teacher-forced texts: same problem + same assistant prefix (up to first answer value),
# with vs without an explicit 'fraction, no decimals' hint, to get a fraction-intent direction at the decision position.
cfgdir='$WSP_ROOT/models/Qwen3-8B'
print([f for f in os.listdir(cfgdir)])
tc=json.load(open(f'{cfgdir}/tokenizer_config.json')) if os.path.exists(f'{cfgdir}/tokenizer_config.json') else {}
print(str(tc.get('chat_template',''))[-700:])
```