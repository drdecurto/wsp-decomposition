```python
# Summarize gen_2 sweep files: accuracy and failure counts
import json, collections
for f in ["gen_2_original.jsonl", "gen_2_s0.5.jsonl", "gen_2_s1.jsonl", "gen_2_s2.jsonl", "gen_2_s4.jsonl"]:
    try:
        n = 0; correct = 0; fail = collections.Counter(); toks = []
        with open(f) as fh:
            for line in fh:
                d = json.loads(line); n += 1
                if str(d.get("correct")) == "True": correct += 1
                else: fail[d.get("failure")] += 1
                try: toks.append(int(d.get("completion_tokens", 0)))
                except: pass
        print(f, "n=", n, "acc=", round(correct/n*100,2) if n else None, "fails=", dict(fail), "mean_tok=", round(sum(toks)/len(toks),1) if toks else None)
    except FileNotFoundError:
        print(f, "missing")
```