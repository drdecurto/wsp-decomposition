```python
import jinja2, json
print('jinja ok', jinja2.__version__)
cfg=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
tmpl=cfg['chat_template']
print(tmpl[-800:])
```