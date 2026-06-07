#!/bin/bash 
SEED=$1 #3
NUM_ENV=$2 #128
EXP_NAME=$3 # rlgames pattern
python runner-pattern.py --task=pattern_postition_task --seed=$SEED --num_envs=$NUM_ENV --headless=True --use_warp=True --experiment_name=$EXP_NAME
#pattern_postition_taska