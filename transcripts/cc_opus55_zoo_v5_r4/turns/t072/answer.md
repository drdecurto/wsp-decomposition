The token counts match exactly, so the last token of each raw text is the digit. I'll write the texts file for pass 9.

```python
# write raw texts for PASS9
json.dump(texts,open(f'{W}/units_texts.json','w'))
open(f'{W}/notes.md','a').write("\n- PASS8 wasted on activations: items append <|im_end|>, pool=last hit im_end (topk at last-1 ok: pos -> ' km' 112,' h' 22,' Wh',' W'; neg -> '\"\\n','\",\\n','\",\"','\"}}','\"},\"'). PASS9: raw texts units_texts.json (verified token counts) mlp_act35 last\n")
len(texts)
```