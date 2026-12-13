```python
# Get chat template to build raw texts exactly
tc=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
ct=tc['chat_template']; i=ct.find('enable_thinking'); print(ct[i-300:i+300])
```