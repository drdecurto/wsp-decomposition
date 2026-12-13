# Build the MGSM second task: 11 languages x 250 parallel problems; split by problem index (no problem in two splits):
# practice 0-99, transfer check 100-149, held-out test 150-249. Rows follow the WSP practice format.
import csv, json, os, hashlib
from huggingface_hub import hf_hub_download
S = "${WSP_ROOT}"; W = S + "/wsp"; O = S + "/data/mgsm"; os.makedirs(O, exist_ok=True); os.makedirs(W + "/practice_mgsm", exist_ok=True)
LANGS = ["bn", "de", "en", "es", "fr", "ja", "ru", "sw", "te", "th", "zh"]
SYS = "Solve the math word problem. Reason briefly, then write the final answer on the last line exactly as: Answer: <number>"
rows = {"practice": [], "transfer": [], "test": []}
for L in LANGS:
    f = hf_hub_download("juletxara/mgsm", f"{L}/test-00000-of-00001.parquet", repo_type="dataset", local_dir=O + "/raw")
    import pyarrow.parquet as pq
    tb = pq.read_table(f).to_pylist()
    if L == "bn": print("columns", list(tb[0].keys()))
    assert len(tb) == 250, (L, len(tb))
    for i, it in enumerate(tb):
        q, a = it["question"], it["answer_number"]
        split = "practice" if i < 100 else ("transfer" if i < 150 else "test")
        rid = hashlib.sha1(f"mgsm|{L}|{i}".encode()).hexdigest()[:24]
        r = {"id": rid, "group_id": f"mgsm{i:03d}", "language": L, "view": "base", "family": "mgsm", "kind": "mgsm",
             "split": split, "item": i, "answer_number": a, "semantic_id": f"mgsm{i:03d}:{L}", "source": "juletxara/mgsm",
             "prompt": [{"role": "system", "content": SYS}, {"role": "user", "content": q}],
             "gold_response": f"Answer: {a}"}
        rows[split].append(r)
with open(W + "/practice_mgsm/practice.jsonl", "w") as f:
    for r in rows["practice"] + rows["transfer"]: f.write(json.dumps(r, ensure_ascii=False) + "\n")
json.dump([r["id"] for r in rows["transfer"]], open(W + "/transfer_check_mgsm.json", "w"))
for k, v in rows.items():
    with open(f"{O}/{k}.jsonl", "w") as f:
        for r in v: f.write(json.dumps(r, ensure_ascii=False) + "\n")
json.dump({"practice": {"rows": len(rows["practice"]), "items": "0-99"}, "transfer_check": {"rows": len(rows["transfer"]), "items": "100-149"},
           "test_excluded": {"rows": len(rows["test"]), "items": "150-249"}, "languages": LANGS, "system_prompt": SYS},
          open(W + "/practice_mgsm/stats.json", "w"), indent=1)
print({k: len(v) for k, v in rows.items()})
