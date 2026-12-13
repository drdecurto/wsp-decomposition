```python
# Get chat template to build raw texts ending exactly at the decision position (pool last = decision token)
md='$WSP_ROOT/models/Qwen3-8B'
print(os.listdir(md))
tc=json.load(open(f'{md}/tokenizer_config.json')) if os.path.exists(f'{md}/tokenizer_config.json') else {}
ct=tc.get('chat_template','')
print(len(ct)); i=ct.find('enable_thinking'); print(ct[i-200:i+300])
```