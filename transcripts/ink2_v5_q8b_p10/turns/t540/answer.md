```python
import jinja2, json
# The teacher-forced items were rendered with the evaluation chat template (enable_thinking=False). Let's render manually per the template logic: since enable_thinking=False, generation prompt = '<|im_start|>assistant\n<think>\n\n</think>\n\n'
def render(messages, enable_thinking=False):
    out = ''
    system = None
    if messages[0]['role'] == 'system':
        system = messages[0]['content']
        out += f'<|im_start|>system\n{system}<|im_end|>\n'
    for m in messages[1:]:
        out += f'<|im_start|>{m["role"]}\n{m["content"]}<|im_end|>\n'
    out += '<|im_start|>assistant\n'
    if enable_thinking is False:
        out += '<think>\n\n</think>\n\n'
    return out
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
items = json.load(open(os.getcwd() + '/tf_items.json'))
d0 = practice[items[0]['id']]
text = render(d0['prompt']) + d0['gold_response']
ids = tok.encode(text).ids
print(len(ids), items[0]['id'])
```