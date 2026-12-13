```python
# Write notes.md to persist findings before editing further
notes = """# Qwen3-8B multilingual math-reasoning edit - progress notes

## Setup
- Work dir: $WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work (cwd)
- load_original() FAILS with MemoryError for shards 3/4 (mmap of ~4GB fails). Cannot read original weights. Workaround: current edited tensors readable via load(name); assumed edit was built as orig + mean_delta (alpha=1).
- gen_1 = 400-problem paired-ish run (or original-only?) id list sample_ids.json (400). Base model acc ~11.75%. Failures: wrong_answer 254, wrong_facts 59, wrong_status 29, invalid_json 4, cut 6, schema 1.
- gen_2 sweep on sweep_ids.json (100 problems, base acc 15.0%):
  s=0.5: 15.0 | s=1: 16.0 | s=2: 16.0 | s=4: 27.0 (invalid_json 1->18, wrong_answer 62->39, wrong_facts 13->6, mean_tok 172->127)
  => direction is right but saved edit (alpha=1) is too weak. Dose-response increasing up to 4.

## Edit built so far (8 tensors, alpha=1 = mean of LoRA deltas across zoo adapters)
model.layers.{22,25,29,30,34,35}.mlp.gate_proj.weight, model.layers.{34,35}.mlp.up_proj.weight
- Found as tensors with largest mean |delta-norm| across the 13 zoo LoRA adapters (top of consensus list), all late-layer MLP gate/up.
- mean_deltas_top8.pt holds md tensors (norm ~0.78-0.90 each).
- consensus_meannorms.npy etc.: per-tensor mean delta norms for all 252 editable tensors.

## Plan
1. Rebuild edit = cur + 3*md  (=> alpha=4 vs original, replicating gen_2_s4 which scored 27% vs 15%).
2. Verify with a paired both-generation pass on 512 FRESH practice problems (exclude sample_ids.json and sweep_ids.json).
3. If clearly better, keep; optionally test alpha=6 (cur+5md) on same 512.

## Rules reminders
- <=8 tensors; no embed/lm_head/norm; no pure constant rescale of a tensor.
- 10 forward passes total; 2 used so far (gen_1, gen_2 sweep). 8 remain.
- Transfer check (rectangle/system/workrate families) happens at the end automatically (512 problems, paired, free).
"""
open("notes.md", "w").write(notes)
print("ok", len(notes))
```