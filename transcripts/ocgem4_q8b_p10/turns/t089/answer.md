```python
# Hypothesis: Load `utils.py` via `exec(open("utils.py").read())` and write `notes.md` so we have a persistent record.
exec(open("utils.py").read())
print("Loaded utils.py via exec! gen1:", len(gen1), "practice:", len(practice_by_id))
```