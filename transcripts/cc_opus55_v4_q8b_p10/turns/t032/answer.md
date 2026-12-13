```python
# Re-orient without touching the blocked path: work folder, notes, kernel state
W='runs/cc_opus55_v4_q8b_p10/work'
print('work files:', sorted(os.listdir(W)))
print(open(f'{W}/notes.md').read()[-3000:])
print('kernel vars:', [k for k in globals() if not k.startswith('_')][:80])
print('edited:', edited())
```