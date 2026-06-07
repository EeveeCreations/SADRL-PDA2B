import torch
from aerial_gym import AERIAL_GYM_DIRECTORY


class task_config:
    seed = -1
    sim_name = "base_sim"
    env_name =  "env_with_obstacles"  # "env_with_obstacles"  we cehck later how it learns against obstacles
    robot_name = "lmf2"
    controller_name = "lmf2_velocity_control"
    args = {}
    num_envs = 128 #1024
    use_warp = True
    headless = True
    device = "cuda:0"

    ### Pattern sepcific
    pattern = "zigzag" # Add   default PAttern    
    n_waypoints = 10
    pattern_scale= 1
    pattern_amplitude=1.0
    pattern_frequency=1.0
    pattern_radius =1.0
    minimum_distance= 1.5

    #reward pattern
    k_scaler = 5
    sigma = 1
    
    action_space_dim = 4
    root_state = 13
    latent_dims = 64
    observation_space_dim = root_state + action_space_dim + latent_dims  
    privileged_observation_space_dim = 0
    episode_len_steps = 100  # real physics time for simulation is this value multiplied by sim.dt

    return_state_before_reset = (
        False  # False as usually state is returned for next episode after reset
    )
    # user can set the above to true if they so desire

    target_min_ratio = [0.90, 0.1, 0.1]  # target ratio w.r.t environment bounds in x,y,z
    target_max_ratio = [0.94, 0.90, 0.90]  # target ratio w.r.t environment bounds in x,y,z

    reward_parameters = {
        "pos_reward_magnitude": 5.0,
        "pos_reward_exponent": 1.0 / 3.5,
        "very_close_to_goal_reward_magnitude": 5.0,
        "very_close_to_goal_reward_exponent": 2.0,
        "getting_closer_reward_multiplier": 10.0,
        "x_action_diff_penalty_magnitude": 0.8,
        "x_action_diff_penalty_exponent": 3.333,
        "z_action_diff_penalty_magnitude": 0.8,
        "z_action_diff_penalty_exponent": 5.0,
        "yawrate_action_diff_penalty_magnitude": 0.8,
        "yawrate_action_diff_penalty_exponent": 3.33,
        "x_absolute_action_penalty_magnitude": 0.1,
        "x_absolute_action_penalty_exponent": 0.3,
        "z_absolute_action_penalty_magnitude": 1.5,
        "z_absolute_action_penalty_exponent": 1.0,
        "yawrate_absolute_action_penalty_magnitude": 1.5,
        "yawrate_absolute_action_penalty_exponent": 2.0,
        "collision_penalty": -100.0,
        ## addd the   following of the  patterns  rewrdas!
        "completion_pattern":3,
        "closeness_to_waypoint": 1,
        "closeness_extreme_waypoint": 2,
        "far_to_waypoint": 0,
        "far_extreme_to_waypoint": -5,
    }

    # def choose_movement(movement,t):
    #     #Where movement is the chosen pattern and  t the ration of this pattern
    #     pathing_offset = None
    #     if movement == "zigzag":
    #         pathing_offset = amplitude * torch.sin(freq * t)
    #     if movement == "circulair_h": #circulair -horiz
    #         pathing_offset = radius * torch.tensor([cos(t), sin(t), 0])
    #     if movement == "circulair_v": #circulair -vertical
    #         pathing_offset = radius * torch.tensor([cos(t), sin(t), 0])
    #     if movement == "S-form": #
    #         pathing_offset = S_amp * torch.sin(0.5 * t)
            

    class vae_config:
        use_vae = True
        latent_dims = 64
        model_file = (
            AERIAL_GYM_DIRECTORY
            + "/aerial_gym/utils/vae/weights/ICRA_test_set_more_sim_data_kld_beta_3_LD_64_epoch_49.pth"
        )
        model_folder = AERIAL_GYM_DIRECTORY
        image_res = (270, 480)
        interpolation_mode = "nearest"
        return_sampled_latent = True

    class curriculum:
        min_level = 15
        max_level = 50
        check_after_log_instances = 1024 # 2048  Change  to lower leverl  cause tehre was nu updatin ;-;
        increase_step = 2
        decrease_step = 1
        success_rate_for_increase = 0.7
        success_rate_for_decrease = 0.6

        def update_curriculim_level(self, success_rate, current_level):
            if success_rate > self.success_rate_for_increase:
                return min(current_level + self.increase_step, self.max_level)
            elif success_rate < self.success_rate_for_decrease:
                return max(current_level - self.decrease_step, self.min_level)
            return current_level

    # def action_transformation_function(action):
    #     clamped_action = torch.clamp(action, -1.0, 1.0)
    #     max_speed = 1.5  # [m/s]
    #     max_yawrate = torch.pi / 3  # [rad/s]
    #     processed_action = clamped_action.clone()
    #     processed_action[:, 0:3] = max_speed*processed_action[:, 0:3]
    #     processed_action[:, 3] = max_yawrate*processed_action[:, 3]
    #     return processed_action

    def action_transformation_function(action):
        clamped_action = torch.clamp(action, -1.0, 1.0)
        max_speed = 2.0  # [m/s]
        max_yawrate = torch.pi / 3  # [rad/s]

        # clamped_action[:, 0:3] = max_speed * clamped_action[:, 0:3]
        # clamped_action[:, 3] = max_yawrate * clamped_action[:, 3]
        # return clamped_action

        max_inclination_angle = torch.pi / 4  # [rad]

        clamped_action[:, 0] += 1.0

        processed_action = torch.zeros(
            (clamped_action.shape[0], 4), device=task_config.device, requires_grad=False
        )
        processed_action[:, 0] = (
            clamped_action[:, 0]
            * torch.cos(max_inclination_angle * clamped_action[:, 1])
            * max_speed
            / 2.0
        )
        processed_action[:, 1] = 0
        processed_action[:, 2] = (
            clamped_action[:, 0]
            * torch.sin(max_inclination_angle * clamped_action[:, 1])
            * max_speed
            / 2.0
        )
        processed_action[:, 3] = clamped_action[:, 2] * max_yawrate
        return processed_action
