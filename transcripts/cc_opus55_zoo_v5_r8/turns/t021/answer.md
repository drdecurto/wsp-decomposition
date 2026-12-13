```python
# Get exact chat template for raw texts
md='$WSP_ROOT/models/Qwen3-8B'
print(os.listdir(md))
tc=json.load(open(f'{md}/tokenizer_config.json')) if os.path.exists(f'{md}/tokenizer_config.json') else {}
ct=tc.get('chat_template','')
print(len(ct)); print(ct[-700:])
```