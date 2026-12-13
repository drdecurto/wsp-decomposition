```python
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
print("listing:", os.listdir(run_dir)[:30])
edited_path = os.path.join(run_dir, "edited")
print("edited exists:", os.path.exists(edited_path))
if os.path.exists(edited_path):
    print("edited contents:", os.listdir(edited_path))
with open(os.path.join(run_dir, "notes.md")) as f:
    content = f.read()
print("notes len:", len(content))
print(content[-3000:])
```