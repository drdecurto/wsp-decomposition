The findings are saved in `notes.md`. Further analysis without knowing the goal would just spend runs, so I'm pausing here.

**Status:**
- **Budget:** 14 of 300 Python runs used, 0 of 10 forward passes, no weights edited.
- **Run-1 bug fixed:** the kernel already starts in the work folder, so `W = '.'`.
- **Main finding:** v3_mined and v3_random are labelled seed 42, but their LoRA A factors match the seed-1 initialisation (cosine 0.993 vs −0.003). They look like fresh seed-1 runs.

**What I need from you:** the task statement. In particular:
1. What should the result be? For example: an audit of the zoo, an edit of the base model toward some behaviour, or identifying a particular adapter.
2. Are there constraints, such as deletion-only edits or a limit on how many entries may change?
3. How is the result scored, for example on the held-out interest/journey/production families?

This one-line cell just confirms the kernel state while you look:

```python
print("edited:", edited(), "| deleted_total:", deleted_total(), "| notes lines:", sum(1 for _ in open('notes.md')))
```