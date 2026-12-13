```python
import jinja2, json
cfg=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
env=jinja2.Environment()
tmpl=env.from_string(cfg['chat_template'])
def render(msgs, enable_thinking=False):
    return tmpl.render(messages=msgs, add_generation_prompt=True, enable_thinking=enable_thinking)
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice':
            rows[r['id']]=r
it=items[0]; r=rows[it['id']]
prompt_text=render(r['prompt'])
print(repr(prompt_text[:200]))
plen=len(tok.encode(prompt_text).ids)
print('prompt len', plen, 'gold', len(tok.encode(r['gold_response']).ids), 'sum', plen+len(tok.encode(r['gold_response']).ids))
```