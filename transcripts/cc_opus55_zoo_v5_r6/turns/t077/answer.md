```python
# Paired E4 vs E3 on confirm8; status lever didn't change wrong_status (58->58) -> revert to E3 unless clear
E4=[json.loads(l) for l in open('gen_10.jsonl')]; m4={x['id']:x for x in E4}
wr=sum((not e['correct']) and m4[e['id']]['correct'] for e in E); rw=sum(e['correct'] and not m4[e['id']]['correct'] for e in E)
print('E3->E4 w->r',wr,'r->w',rw)
shutil.rmtree('edited',ignore_errors=True) if False else None
for n in edited(): drop_edit(n)
for f in os.listdir('best_e3'):
    pass
from safetensors.torch import load_file
import glob
print(glob.glob('best_e3/*')[:5])
```