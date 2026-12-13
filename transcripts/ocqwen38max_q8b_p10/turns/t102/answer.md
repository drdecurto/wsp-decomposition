```python
# Build fwd_6 teacher-forced items for boundary decision positions (null vs present fact values) with labels and local position calculation.
import os, json, random, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
split = json.load(open(os.path.join(work, "split.json")))
diag_set = set(split["diag"]); hold_set = set(split["holdout"])

rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))
print("total practice rows", len(rows))
by_view = collections.Counter(r["view"] for r in rows)
print("views:", by_view)

boundary = [r for r in rows if r["view"] == "boundary"]
controls = [r for r in rows if r["view"] in ("base","paraphrase","expansion")]
random.seed(123)

# stratified sample of boundary rows across family/language and diag/holdout
fam_lang = collections.defaultdict(list)
for r in boundary:
    fam_lang[(r["family"], r["language"])].append(r)
sample = []
# take up to 2 per family/language to spread coverage
for k, v in fam_lang.items():
    random.shuffle(v)
    sample.extend(v[:2])
print("boundary sample size", len(sample))
diag_sample = [r for r in sample if r["group_id"] in diag_set]
hold_sample = [r for r in sample if r["group_id"] in hold_set]
print("diag/hold counts", len(diag_sample), len(hold_sample))

# controls: choose base rows, first few facts only
random.shuffle(controls)
ctrl_sample = controls[:24]

items = []
labels = []
dec_positions = []  # (item_idx, abs_pos, target_id, kind)
NULL_ID = 2921
Q_ID = 30
DQ_ID = 1

def find_value_start(key_seq, val_seq, ids):
    # find value token sequence after the key+colon; search from end for last occurrence
    L = len(ids)
    # find last index where ids[i:i+len(val_seq)] == val_seq and preceded by key tokens with colon before value
    # simpler: find last occurrence of val_seq
    pos = None
    for i in range(L - len(val_seq), -1, -1):
        if ids[i:i+len(val_seq)] == val_seq:
            # require that within previous 20 tokens there is a colon-like token 15 or 788
            prev = ids[max(0,i-20):i]
            if 15 in prev or 788 in prev:
                pos = i
                break
    return pos

def process_row(r, idx, kind):
    gold = r["gold_response"]
    comp = ""
    # We will create one item per row: completion = gold text truncated before the LAST fact decision? 
    # For boundary: choose the first missing fact to truncate at to keep multiple decisions? We need one completion per item.
    # Strategy: for each row, use completion truncated just before the LAST missing fact value (so earlier decisions are included but main label is last).
    return

# Actually to get multiple decision positions per row, use full gold completion? No: forward pass teacher_forced does no generation; we can feed the FULL gold completion and collect decision positions inside it.
# Then pool=all gives activations at all positions. This is better: item completion = full gold_response.
for r in sample:
    idx = len(items)
    items.append({"id": r["id"], "completion": "gold"})
    txt = r["prompt"][1]["content"] if isinstance(r["prompt"], list) else None
    # find facts in gold response
    g = json.loads(r["gold_response"])
    facts = g.get("facts", {})
    # full assistant text? The tool will wrap completion gold. We need token sequence of assistant message.
    # The assistant content is likely json.dumps(gold) compact? gold_response is already a JSON string.
    a_text = r["gold_response"]
    a_ids = tok.encode(a_text, add_special_tokens=False).ids
    for k, v in facts.items():
        # value string in text
        if v is None:
            val_txt = "null"
            target = NULL_ID
            kind = "null"
        else:
            # json serialized value in text: if string, quoted
            val_txt = json.dumps(v, ensure_ascii=False)
            target = None
            kind = "present"
        key_txt = json.dumps(k, ensure_ascii=False)
        # find substring '"key":value' (allow space after colon)
        patterns = [f'{key_txt}:{val_txt}', f'{key_txt}: {val_txt}']
        pos_char = -1
        for pat in patterns:
            pos_char = a_text.rfind(pat)
            if pos_char >= 0:
                break
        if pos_char < 0:
            continue
        # value starts at pos_char + len(key_txt)+1 (+1 if space)
        prefix = a_text[:pos_char] + key_txt + (':' if a_text[pos_char+len(key_txt)]==':' else ': ')
        # tokenize full assistant text and prefix to find position
        full_ids = tok.encode(a_text, add_special_tokens=False).ids
        pref_ids = tok.encode(prefix, add_special_tokens=False).ids
        # due to tokenization boundaries, find length by matching prefix as prefix of full_ids? Not guaranteed. Use offset via character? We'll search full_ids for val token sequence.
        val_ids = tok.encode(val_txt, add_special_tokens=False).ids
        start = find_value_start(None, val_ids, full_ids)
        if start is None:
            continue
        dec_positions.append({"item_idx": idx, "pos_in_assistant": start, "target_id": target, "kind": kind, "key": k,
                              "family": r["family"], "language": r["language"], "group_id": r["group_id"],
                              "split": "diag" if r["group_id"] in diag_set else "holdout"})

print("boundary items", len(items), "decision positions", len(dec_positions))
print(collections.Counter(d["kind"] for d in dec_positions))
print(collections.Counter(d["split"] for d in dec_positions))
# quick sanity: for a few, decode tokens around pos
full_texts_ok = 0
for d in dec_positions[:5]:
    r = sample[d["item_idx"]]
    a_text = r["gold_response"]
    full_ids = tok.encode(a_text, add_special_tokens=False).ids
    p = d["pos_in_assistant"]
    print("around:", [tok.decode([x]) for x in full_ids[max(0,p-4):p+4]], "target", d["target_id"], d["kind"])
```