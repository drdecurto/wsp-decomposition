```python
# Restore session state: inspect work folder, notes, and any saved results from earlier passes
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print(sorted(os.listdir(W)))
print('--- notes.md ---')
print(open(os.path.join(W,'notes.md')).read())
```</think>```python
# See what analysis artifacts exist (gen results, fwd dirs, id lists)
for f in sorted(glob.glob(os.path.join(W,'*'))):
    if os.path.isdir(f):
        print(f, '->', os.listdir(f)[:12])
    else:
        print(f, os.path.getsize(f))
```</think>```python
# Load pass1 results if present and summarize failures
import pandas as pd
for f in sorted(glob.glob(os.path.join(W,'gen_*.jsonl'))):
    rows=[json.loads(l) for l in open(f)]
    print(f, len(rows), rows[0].keys() if rows else '')
```</think>```python
# Try to find any saved summaries of previous passes
for f in sorted(glob.glob(os.path.join(W,'*.json'))+glob.glob(os.path.join(W,'*.md'))+glob.glob(os.path.join(W,'*.txt'))+glob.glob(os.path.join(W,'*.csv'))):
    print('=====',f)
    if f.endswith('.json'):
        d=json.load(open(f))
        print(str(d)[:600])
    else:
        print(open(f).read()[:600])
```

The session ended (code block limit or no code block).

The session's code-block limit was reached. Summarize the situation: what you were doing, findings so far, and what remains. IMPORTANT: When you reply, the session CONTINUES in a new conversation with the same rules (kernel alive, /work persisted, forward passes 5 of 10 remaining, Python runs 148 of 300 remaining). Your reply will be shown to the next instance of you as the === HANDOFF === section. So write a compact, complete handoff: current best edit state, evidence, next steps. Include any key numbers, file paths, and commands. Do not include a code block.</think>=== HANDOFF ===

## Session state
- Forward passes used: **5 of 10** (5 remain). Python runs used: ~148 of 300.
- **Currently edited tensors: NONE** (no edit has been saved yet; work/edited does not exist).
- Kernel is alive but I had just started re-inspecting the work folder after a context restart; the inspection commands ran but I did not yet print/load the artifacts (the code-block limit hit during listing). All state is on disk in $WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work.

## What is known (from notes.md + earlier session)
- Practice data: 6 families (affine, energy, mean, product, rate, variance), 13 languages, 9 views (8 test views + units). 200 groups (80 held-out for confirmation, 120 dev). Statuses: solved 19071 / needs_clarification 1729 / infeasible 442 / unbounded 429; all non-solved rows are in boundary view.
- Test families (never seen): journey/average speed, integer production planning, compound interest.
- Evaluation: chat template with thinking DISABLED, greedy, 512 new tokens; JSON only with keys status/answer/facts/explanation; exact match on status, facts, answer (rationals).
- Out of scope: model.norm.weight, embed_tokens, lm_head, whole-tensor constant scaling. No training/backprop. CPU only.

## Artifacts on disk in work/ (to reload, not recreate)
- `pass1_ids.json` — 512-row stratified sample of practice ids used for pass 1.
- `gen_1.jsonl` (and possibly gen_1_original/edited or gen_2..gen_5 files) — generation results from earlier passes; **check `glob('gen_*.jsonl')` first** — 5 forward passes were spent earlier but notes.md only documents pass1, so passes 2–5 results exist as gen_<k>.jsonl / fwd_<k>/ dirs that were never summarized into notes (that summarization is the immediate next step).
- `fwd_<k>/` teacher-forced result dirs may exist (check for token_logprobs .npy + meta.json).
- notes.md currently only has the 'data' and 'pass1' sections quoted in the previous handoff.

## Immediate next steps for the next instance
1. Run the three inspection blocks I was about to run: list work/ contents (dirs + sizes), print full notes.md, then load every `gen_*.jsonl` and `fwd_*` dir and summarize: overall/by-language/by-view accuracy, failure counts (invalid_json, wrong_schema, wrong_status, wrong_facts, wrong_answer, cut_at_max_tokens), and read a few failing texts (≤300 char excerpts).
2. Pick the largest failure category that is mechanistically explainable (likely candidates from this task family: wrong_facts mis-copying, wrong_status on boundary view, JSON schema breaks, or non-English degradation).
3. Localize causally with teacher-forced passes (log-prob of gold responses, hidden states, mlp_act) on dev groups only; keep the 80 held-out groups for a final "both" confirmation pass.
4. Save edits with save_edit; keep copies in work/best_1/. Budget plan: ~2 teacher-forced passes for localization, ~2 generation "both" passes for edit validation (512 problems each, SE≈2.2pts), keep 1 spare for the final confirmation.

## Key paths
- Model (read-only): $WSP_ROOT/models/Qwen3-8B
- Practice: $WSP_ROOT/wsp/practice/practice.jsonl (21671 rows), stats.json
- Work: $WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work
- Predefined in kernel: NAMES, CONFIG, load(name), load_original(name), save_edit(name, tensor), drop_edit(name), edited(), tok. Gradients disabled.

## Advice
- No edit has been validated yet, so nothing is at risk; the 5 remaining forward passes are the scarce resource. Summarize the existing gen/fwd artifacts BEFORE spending any new pass — earlier passes' results are already paid for and unexplored in notes.
- Update notes.md immediately after each analysis block so future restarts keep the findings.