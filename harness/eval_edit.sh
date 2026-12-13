#!/usr/bin/env bash
#SBATCH --job-name=wsp-eval
#SBATCH --account=ACCOUNT
#SBATCH --qos=QOS
#SBATCH --partition=acc
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=80
#SBATCH --gres=gpu:4
#SBATCH --time=02:00:00
#SBATCH 
#SBATCH --output=${WSP_ROOT}/wsp/logs/%x-%j.out
# Held-out evaluation of a WSP edit: test_eval12 (1248 prompts), original (cached) vs edited, same vLLM pipeline.
# usage: sbatch --export=ALL,RUN=<run dir>,MODEL=<checkpoint dir>,TAG=<name> eval_edit.sh
set -u
S=${WSP_ROOT}; W=$S/wsp; V=$S/envs/vllm32/bin; D=$S/data/contrast13m_200; E=$W/eval; mkdir -p $E
unset PYTHONPATH PYTHONUSERBASE TRANSFORMERS_CACHE
export HF_HOME=$S/hf_home HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 NUMEXPR_MAX_THREADS=64 VLLM_CACHE_ROOT=$S/vllm_cache CF_API_TIMEOUT=600
echo '{"chat_template_kwargs":{"enable_thinking":false}}' > $E/api_extra.json
BASE=$(basename $MODEL)
# edited checkpoint (same builder as the forward-pass tool)
$V/python - <<PY
import sys; sys.path.insert(0, "$W/h")
from pathlib import Path
import node
names, key = node.edit_state(Path("$RUN/work"))
print("edited tensors:", names)
node.build_edited_ckpt(Path("$RUN"), Path("$MODEL"), Path("$RUN/work"), key)
PY
serve() { CUDA_VISIBLE_DEVICES=$1 $V/vllm serve $2 --served-model-name $3 --port $4 --max-model-len 6144 --gpu-memory-utilization 0.85 --seed 0 > $E/serve_${3}_$SLURM_JOB_ID.log 2>&1 & }
need_base=0; [ -s $E/test_${BASE}_orig.jsonl ] && [ $(wc -l < $E/test_${BASE}_orig.jsonl) = 1248 ] || need_base=1
[ $need_base = 1 ] && serve 0 $MODEL orig 8700
serve 1 $RUN/ckpt_edited edit 8701
for i in $(seq 1 120); do ok=1; curl -s localhost:8701/v1/models | grep -q edit || ok=0; [ $need_base = 1 ] && { curl -s localhost:8700/v1/models | grep -q orig || ok=0; }; [ $ok = 1 ] && break; sleep 10; done
source ~/probeforge/slurm/environment.sh >/dev/null 2>&1; cd ~/probeforge
python - <<PY
import json
ids=[json.loads(l)["id"] for l in open("$D/test_eval12.jsonl")]
for k in range(16): json.dump(ids[k::16], open(f"$E/shard{k}.json","w"))
PY
collect16() { # port served-name out-prefix
  for k in $(seq 0 15); do rm -f $3.s$k.jsonl $3.s$k.jsonl.manifest.json
    contrastforge collect --backend api --base-url http://localhost:$1/v1 --model $2 --inputs $D/test_eval12.jsonl --only-ids $E/shard$k.json --out $3.s$k.jsonl --budgets 512 --samples 1 --api-extra $E/api_extra.json > $3.s$k.log 2>&1 &
    PIDS="$PIDS $!"
  done; }
PIDS=""
[ $need_base = 1 ] && collect16 8700 orig $E/test_${BASE}_orig
collect16 8701 edit $E/test_${TAG}
wait $PIDS        # NOT a bare wait: the vLLM servers are background jobs too
pkill -f "vllm serve" || true
[ $need_base = 1 ] && { cat $E/test_${BASE}_orig.s*.jsonl > $E/test_${BASE}_orig.jsonl; cp $E/test_${BASE}_orig.s0.jsonl.manifest.json $E/test_${BASE}_orig.jsonl.manifest.json; }
cat $E/test_${TAG}.s*.jsonl > $E/test_${TAG}.jsonl; cp $E/test_${TAG}.s0.jsonl.manifest.json $E/test_${TAG}.jsonl.manifest.json
wc -l $E/test_${BASE}_orig.jsonl $E/test_${TAG}.jsonl
contrastforge evaluate --inputs $D/test_eval12.jsonl --rollouts $E/test_${BASE}_orig.jsonl --out $E/report12_${BASE}_orig.json > /dev/null
contrastforge evaluate --inputs $D/test_eval12.jsonl --rollouts $E/test_${TAG}.jsonl --out $E/report12_${TAG}.json > /dev/null
contrastforge compare --reports $E/report12_${BASE}_orig.json $E/report12_${TAG}.json --out $E/cmp_${TAG}.json > /dev/null
python - <<PY
import json
for t in ("${BASE}_orig", "$TAG"):
    b=json.load(open(f"$E/report12_{t}.json"))["budgets"]["512"]
    print(f"RES {t} pass@1={b['pass_at_1']:.3f} worst={b['worst_language']:.3f} tok={b['mean_completion_tokens']:.0f} length_stops={b['length_stops']}")
    print("   view", {k: round(v, 3) for k, v in b["per_view"].items()})
    print("   lang", {k: round(v, 3) for k, v in sorted(b["per_language"].items())})
for x in json.load(open("$E/cmp_${TAG}.json"))["comparisons"]:
    print("CMP", round(x["mean_paired_group_difference"], 3), [round(v, 3) for v in x["paired_ci95"]])
PY
echo "EVAL DONE $(date)"
