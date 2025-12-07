#!/usr/bin/env bash

BASE="python ppo_continuous_action_pattern.py "
seed=(30998 21207 25216) # same  random  seeds as used before
TASK="pattern_postition_task"
$BASE  tee "pattern/thistries.log"

# --- NWaypoints ---
for nway in 10 11 12 15 20; do  # Default zigzag, 0.3
  for seed in "${SEEDS[@]}"; do
    $BASE --task "$TASK" --n-waypoints "$nway" --seed "$seed" \
      --experiment_name "sur_nway_${nway}_s${seed}" \
      | tee "runs/logs/sur_nway_${nway}_s${seed}.log"
  done
done

# # --- Accuracy ---
# for acc in 0.0 0.3 0.5 0.7 1; do # Default zigzag, 10
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --mininum_distance "$acc" --seed "$seed" \
#       --experiment_name "sur_acc_${acc}_s${seed}" \
#       | tee "runs/logs/sur_acc_${acc}_s${seed}.log"
#   done
# done

# # --- Patterns---
# for pattern in "zigzag" "circle-h" "circle-v" "s-form"; do # Default 10, 0.3
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --pattern "$pattern" --seed "$seed" \
#       --experiment_name "sur_pattern_${pattern}_s${seed}" \
#       | tee "runs/logs/sur_pattern_${pattern}_s${seed}.log"
#   done
# done
