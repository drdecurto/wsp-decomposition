```python
# Hypothesis: Check what happened in Python runs 1..55 before the handoff!
# Wait: in Python run 55 (shown in the handoff message), we saw:
# affine    :  41 /  43 wrong_answer cases have exact numerator & denominator in explanation!
# rate      :  53 /  53 wrong_answer cases have exact numerator & denominator in explanation!
# energy    :  49 /  69 wrong_answer cases have exact numerator & denominator in explanation!
# mean      :  24 /  65 wrong_answer cases have exact numerator & denominator in explanation!
# product   :   7 /  30 wrong_answer cases have exact numerator & denominator in explanation!
# variance  :  16 /  65 wrong_answer cases have exact numerator & denominator in explanation!
#
# Let's check why the model wrote the exact numerator and denominator in `explanation`, and what happens in `gen1`!
# Wait: in `gen1`:
# Every single response (503/512) starts with:
# `{\n  "status": ...,\n  "answer": ...,\n  "facts": ...,\n  "explanation": ...\n}`
# Why does the model ALWAYS start with `{\n  "status":`?
# Because the system prompt says:
# "Return only JSON with status, answer, facts, and explanation."
# (In all 13 languages, the system prompt lists the 4 keys in the exact order: `status`, `answer`, `facts`, `explanation`!)
#
# Wait: let's check what happens at the VERY FIRST tokens of the assistant's generation!
# Let's tokenize the responses in `gen1` and see what tokens the model generates at positions 0, 1, 2, 3, 4...
from tokenizers import Tokenizer
tok = Tokenizer.from_file("$WSP_ROOT/models/Qwen3-8B/tokenizer.json")

first_toks = Counter()
for r in gen1:
    ids = tok.encode(r["response"], add_special_tokens=False).ids
    first_toks[tuple(tok.id_to_token(i) for i in ids[:8])] += 1

for k, v in first_toks.most_common(10):
    print(f"  [{v:3d}] {k}")
```