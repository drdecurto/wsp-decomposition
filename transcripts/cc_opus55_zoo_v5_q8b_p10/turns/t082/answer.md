```python
# inspect new invalid_json in edited pass 9
E9=rd('gen_9_edited.jsonl')
for r in [r for r in E9 if r['failure']=='invalid_json'][:4]:
    t=r['response']
    try: json.loads(t)
    except Exception as e: print(str(e)[:80], '|', repr(t[max(0,e.pos-60):e.pos+40]) if hasattr(e,'pos') else '')
with open('notes.md','a') as f: f.write("- pass9 both (512 train-fam unseen rows, 3x): 20.3%->23.6% (+3.3 se1.15, 26 w->r, 9 r->w). invalid_json 4->18, wrong_facts 62->46.\n")
```