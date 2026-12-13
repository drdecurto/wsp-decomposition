```python
# Verify edited tensor loads correctly and equals original
name = "model.layers.30.mlp.gate_proj.weight"
curr = load(name)
orig = load_original(name)
print("load works:", curr is not None, "same:", torch.allclose(curr, orig))
# Check edit_info and save a notes file
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
with open(os.path.join(work,"notes.md"),"w") as f:
    f.write("Diagnosis: primary failure mode is wrong_answer (~72% of errors) across all views/languages; counterfactual/boundary/expansion cause reasoning errors. Gate_proj edit at layer 30 had mixed effect (+2 correct but more schema/invalid_json at strength 1). Restored original. No targeted repair confirmed with statistical significance; kept original to avoid harm.\n")
print("notes written")
# List edited files
print("edited files:", os.listdir(os.path.join(work,"edited")))
```

