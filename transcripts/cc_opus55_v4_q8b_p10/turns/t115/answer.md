```python
# Restore L30 negation edit (s2 = negate column 10611) alongside L28 s3; verify against best_1
n30='model.layers.30.mlp.down_proj.weight'
W30=load_original(n30).clone(); W30[:,10611]*=-1
print(os.listdir(f'{W}/best_1'))
save_edit(n30,W30); print(edited())
import glob; print(os.path.exists('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))
```