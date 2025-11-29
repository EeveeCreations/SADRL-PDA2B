#!/usr/bin/env bash

SEEDS=(30998 21207 25216)
TASK="position_setpoint_task"
BASE="python ppo_continuous_action_base_lr.py"

# # --- Learning rate sweep ---
# for lr in 0.0002 0.00005 0.00002 0.00001 0.000005; do
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --learning-rate "$lr" --seed "$seed" \
#       --experiment_name "ablate_lr_${lr}_s${seed}" \
#       | tee "runs/logs/ablate_lr_${lr}_s${seed}.log"
#   done
# done

# # --- Entropy coefficient sweep ---
# for ent in 1e-4 1e-3 1e-2 1e-1 1; do
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --ent-coef "$ent" --seed "$seed" \
#       --experiment_name "ablate_ent_${ent}_s${seed}" \
#       | tee "runs/logs/ablate_ent_${ent}_s${seed}.log"
#   done
# done

# --- Number of gamma ---
for gamma in  0.0; do ## 0.9 0.95 0.99 1 Not forget  to rerun with only 0.0  with the base_lr  ba sue i forgto to add
  for seed in "${SEEDS[@]}"; do
    $BASE --task "$TASK" --gamma "$gamma" --seed "$seed" \
      --experiment_name "ablate_lr_gamma_${gamma}_s${seed}" \
      | tee "runs/logs/ablate_lr_gamma_${gamma}_s${seed}.log"
  done
done


# # --- Number of gea-gamma ---
# for gea_lamb in 0.0 0.9 0.95 0.99 1; do
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --gea-lamb "$gea_lamb" --seed "$seed" \
#       --experiment_name "ablate_gea_lamb_${gea_lamb}_s${seed}" \
#       | tee "runs/logs/ablate_gea_lamb_${gea_lamb}_s${seed}.log"
#   done
# done



# # --- Number of steps sweep ---
# for steps in 32 64 128 256; do
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --num-steps "$steps" --seed "$seed" \
#       --experiment_name "ablate_steps_${steps}_s${seed}" \
#       | tee "runs/logs/ablate_steps_${steps}_s${seed}.log"
#   done
# done

# # --- Update epochs sweep ---
# for epoch in 2 4 8; do
#   for seed in "${SEEDS[@]}"; do
#     $BASE --task "$TASK" --update-epochs "$epoch" --seed "$seed" \
#       --experiment_name "ablate_epochs_${epoch}_s${seed}" \
#       | tee "runs/logs/ablate_epochs_${epoch}_s${seed}.log"
#   done
# done
