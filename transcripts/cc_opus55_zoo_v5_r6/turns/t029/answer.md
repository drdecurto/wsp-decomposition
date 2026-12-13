```python
# Check the chat template for non-thinking generation prompt
import glob
p='$WSP_ROOT/models/Qwen3-8B'
print(os.listdir(p))
tc=json.load(open(p+'/tokenizer_config.json'))
t=tc['chat_template']; i=t.find('add_generation_prompt'); print(t[i-50:i+400])
```