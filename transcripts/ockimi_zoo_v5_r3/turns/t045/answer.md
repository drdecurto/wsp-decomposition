```python
# Hypothesis: the earlier q/k candidate is the only edit with no full-panel accuracy loss and fewer truncations; restore it for the automatic transfer check rather than keep the unsupported mid-layer edit.
print('cand6 files',[(os.path.basename(x),os.path.getsize(x)) for x in glob.glob('cand6/*')][:20])
print('edited files',[(os.path.basename(x),os.path.getsize(x)) for x in glob.glob('edited/*')][:20])
# candidate7 confirmation details archived
json.dump({'candidate':'midlayer_down_rank1_strength2','panel512_delta':-3,'n':512,'se':0.0098,'wrong_to_right':11,'right_to_wrong':14},open(work+'/candidate7_panel_result.json','w'),indent=2)
for n in list(edited()): drop_edit(n)
# inspect saved cand6 naming
print('after drop',edited())
```