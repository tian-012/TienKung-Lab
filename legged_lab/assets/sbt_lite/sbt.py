# Copyright (c) 2021-2024, The RSL-RL Project Developers.
# All rights reserved.
# Original code is licensed under the BSD-3-Clause license.
#
# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# Copyright (c) 2025-2026, The Legged Lab Project Developers.
# All rights reserved.
#
# Copyright (c) 2025-2026, The TienKung-Lab Project Developers.
# All rights reserved.
# Modifications are licensed under the BSD-3-Clause license.
#
# This file contains code derived from the RSL-RL, Isaac Lab, and Legged Lab Projects,
# with additional modifications by the TienKung-Lab Project,
# and is distributed under the BSD-3-Clause license.

"""Configuration for Unitree robots.

The following configurations are available:

* :obj:`G1_MINIMAL_CFG`: G1 humanoid robot with minimal collision bodies

Reference: https://github.com/unitreerobotics/unitree_ros
"""

import isaaclab.sim as sim_utils
from isaaclab.actuators import ImplicitActuatorCfg
from isaaclab.assets.articulation import ArticulationCfg

from legged_lab.assets import ISAAC_ASSET_DIR

SBTLITE_CFG = ArticulationCfg(
    spawn=sim_utils.UsdFileCfg(
        usd_path=f"{ISAAC_ASSET_DIR}/sbt_lite/usd/sbt_lite.usd",
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=1000.0,
            max_angular_velocity=1000.0,
            max_depenetration_velocity=1.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=True, solver_position_iteration_count=8, solver_velocity_iteration_count=4
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 1.03),
        joint_pos={
            "left_hip_roll_joint": 0.0,
            "left_hip_pitch_joint": -0.1,
            "left_hip_yaw_joint": 0.0,
            "left_knee_joint": -0.25,
            "left_ankle_pitch_joint": 0.17,
            "left_ankle_roll_joint": 0.0,
            "right_hip_roll_joint": 0.0,
            "right_hip_pitch_joint": -0.1,
            "right_hip_yaw_joint": 0.0,
            "right_knee_joint": -0.25,
            "right_ankle_pitch_joint": 0.17,
            "right_ankle_roll_joint": 0.0,
        },
        joint_vel={".*": 0.0},
    ),
    soft_joint_pos_limit_factor=0.9,
    actuators={
        "legs": ImplicitActuatorCfg(
            joint_names_expr=[
                '.*_hip_roll_joint',
                '.*_hip_yaw_joint',
                '.*_hip_pitch_joint',
                '.*_knee_joint'
            ],
            effort_limit_sim={
                '.*_hip_roll_joint': 267,
                '.*_hip_yaw_joint': 121,
                '.*_hip_pitch_joint': 267,
                '.*_knee_joint': 267
            },
            velocity_limit_sim={
                '.*_hip_roll_joint': 13.92,
                '.*_hip_yaw_joint': 7.17,
                '.*_hip_pitch_joint': 13.92,
                '.*_knee_joint': 13.92
            },
            stiffness={
                ".*_hip_roll_.*": 150.0,
                ".*_hip_yaw_.*": 150.0,
                ".*_hip_pitch_.*": 150.0,
                ".*_knee_.*": 200.0
            },
            damping={
                ".*_hip_roll_.*": 2.0,
                ".*_hip_yaw_.*": 2.0,
                ".*_hip_pitch_.*": 2.0,
                ".*_knee_.*": 4.0
            },
        ),
        "feet": ImplicitActuatorCfg(
            joint_names_expr=[
                '.*_ankle_pitch_joint',
                '.*_ankle_roll_joint'
            ],
            effort_limit_sim={
                '.*_ankle_pitch_joint': 42,
                '.*_ankle_roll_joint': 42
            },
            velocity_limit_sim={
                '.*_ankle_pitch_joint': 6.7,
                '.*_ankle_roll_joint': 6.7
            },
            stiffness={
                ".*_ankle_pitch_.*": 60.0,
                ".*_ankle_roll_.*": 40.0,
            },
            damping={
                ".*_ankle_pitch_.*": 2.0,
                ".*_ankle_roll_.*": 2.0,
            },
        )
    }
        # "arms": ImplicitActuatorCfg(
        #     joint_names_expr=[
        #         "shoulder_pitch_.*_joint",
        #         "shoulder_roll_.*_joint",
        #         "shoulder_yaw_.*_joint",
        #         "elbow_pitch_.*_joint",
        #     ],
        #     effort_limit_sim={
        #         "shoulder_pitch_.*_joint": 52.5,
        #         "shoulder_roll_.*_joint": 52.5,
        #         "shoulder_yaw_.*_joint": 52.5,
        #         "elbow_pitch_.*_joint": 52.5,
        #     },
        #     velocity_limit_sim={
        #         "shoulder_pitch_.*_joint": 14.1,
        #         "shoulder_roll_.*_joint": 14.1,
        #         "shoulder_yaw_.*_joint": 14.1,
        #         "elbow_pitch_.*_joint": 14.1,
        #     },
        #     stiffness={
        #         "shoulder_pitch_.*_joint": 60,
        #         "shoulder_roll_.*_joint": 20,
        #         "shoulder_yaw_.*_joint": 10,
        #         "elbow_pitch_.*_joint": 10,
        #     },
        #     damping={
        #         "shoulder_pitch_.*_joint": 3,
        #         "shoulder_roll_.*_joint": 1.5,
        #         "shoulder_yaw_.*_joint": 1,
        #         "elbow_pitch_.*_joint": 1,
        #     },
        # ),
#     },
)
