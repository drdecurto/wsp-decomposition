#!/usr/bin/env bash
#SBATCH --job-name=wsp-pair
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
# Two WSP runs on one node: RUN1 on GPUs 0,1 (ports 8600/8601), RUN2 on GPUs 2,3 (ports 8610/8611).
S=${WSP_ROOT}; W=$S/wsp
unset PYTHONPATH PYTHONUSERBASE TRANSFORMERS_CACHE
export HF_HOME=$S/hf_home HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 NUMEXPR_MAX_THREADS=32
DEADLINE=$(( $(date +%s) + 112*60 ))
pids=()
for k in 1 2; do eval R=\$RUN$k; [ -n "$R" ] || continue; [ -f $R/STOP ] && continue
  if [ $k = 1 ]; then G=0,1; PB=8600; else G=2,3; PB=8610; fi
  $S/envs/vllm32/bin/python $W/h/node.py --run $R --model $MODEL --practice $(/usr/bin/python3 -c "import json;print(json.load(open(\"$R/config.json\")).get(\"practice_dir\",\"$W/practice\"))") --deadline $DEADLINE --gpus $G --port-base $PB > $R/node_job_$SLURM_JOB_ID.log 2>&1 &
  pids+=($!); done
wait "${pids[@]}"; echo "pair node exit $(date)"
