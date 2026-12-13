#!/usr/bin/env bash
#SBATCH --job-name=wsp-node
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
# usage: sbatch --export=ALL,RUN=<run dir>,MODEL=<checkpoint dir> wsp_node.sbatch
S=${WSP_ROOT}; W=$S/wsp
unset PYTHONPATH PYTHONUSERBASE TRANSFORMERS_CACHE
export HF_HOME=$S/hf_home HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 NUMEXPR_MAX_THREADS=64
DEADLINE=$(( $(date +%s) + 112*60 ))
$S/envs/vllm32/bin/python $W/h/node.py --run $RUN --model $MODEL --practice $(/usr/bin/python3 -c "import json;print(json.load(open(\"$RUN/config.json\")).get(\"practice_dir\",\"$W/practice\"))") --deadline $DEADLINE
echo "node exit $? $(date)"
