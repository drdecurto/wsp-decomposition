```python
# Hypothesis: inspect paired changes and failure examples from gen_4 to understand gains vs invalid_json before using next forward pass.
import json, collections, os, statistics
work="runs/ocqwen38max_zoo_q8b_p10/work"
orig = {json.loads(l)["id"]: json.loads(l) for l in open(f"{work}/gen_4_original.jsonl")}
s25 = {json.loads(l)["id"]: json.loads(l) for l in open(f"{work}/gen_4_s2.5.jsonl")}
s275 = {json.loads(l)["id"]: json.loads(l) for l in open(f"{work}/gen_4_s2.75.jsonl")}

ids = list(orig.keys())
print("n", len(ids))

def transitions(a,b):
    wr=[]; rw=[]
    for i in ids:
        ca=a[i].get("correct"); cb=b[i].get("correct")
        if ca and not cb: wr.append(i)
        if not ca and cb: rw.append(i)
    return rw, wr

rw25, wr25 = transitions(orig, s25)
rw275, wr275 = transitions(orig, s275)
print("s2.5 right->wrong", len(rw25), "wrong->right", len(rw25))
print("s2.75 right->wrong", len(rw275), "wrong->right", len(rw275))

def meta_counts(idlist, d):
    c=collections.Counter((d[i].get("view"), d[i].get("language")) for i in idlist)
    return c.most_common(12)

print("\ns2.5 wrong->right by view/lang:", meta_counts(rw25, s25))
print("s2.5 right->wrong by view/lang:", meta_counts(wr25, s25))

# failure transitions by failure type
trans_fail=collections.Counter((orig[i].get("failure"), s25[i].get("failure")) for i in ids if not orig[i].get("correct") or not s25[i].get("correct"))
print("\nTop failure transitions original->s2.5")
for k,v in sorted(trans_fail.items(), key=lambda x:-x[1])[:20]: print(k,v)

# Example invalid_json in s2.5 that original valid wrong_answer
inv=[i for i in ids if s25[i].get("failure")=="invalid_json" and orig[i].get("failure") in ("wrong_answer", None)]
print("\n# invalid from orig wrong_answer/correct:", len(inv))
for i in inv[:2]:
    print("\nID", i, "view", s25[i]["view"], "lang", s25[i]["language"])
    print("orig resp:", repr(orig[i]["response"][:250]))
    print("s25 resp :", repr(s25[i]["response"][:250]))

# Example wrong->right
for i in rw25[:3]:
    print("\nWRONG->RIGHT", i, s25[i]["view"], s25[i]["language"])
    print("orig fail", orig[i].get("failure"), "resp", repr(orig[i]["response"][:200]))
    print("s25 resp", repr(s25[i]["response"][:200]))
```