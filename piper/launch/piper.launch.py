import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
import xacro


def generate_launch_description():
    # Get package paths
    piper_path = get_package_share_directory("piper")
    piper_description_path = get_package_share_directory("piper_description")
    
    # Load and process xacro file
    xacro_file = os.path.join(piper_description_path, "urdf", "piper.xacro")
    doc = xacro.parse(open(xacro_file))
    xacro.process_doc(doc)
    robot_description = {"robot_description": doc.toxml()}

    # Path to controller config
    controller_config_file = os.path.join(
        piper_path, "config", "pipers_controllers_mujoco.yaml"
    )

    # Define the mujoco model path - assuming it's in piper_description/mujoco_model
    mujoco_model_path = os.path.join(piper_description_path, "mujoco_model", "piper_description.xml")

    # Main control node
    node_mujoco_ros2_control = Node(
        package="mujoco_ros2_control",
        executable="mujoco_ros2_control",
        output="screen",
        parameters=[
            robot_description,
            controller_config_file,
            {"mujoco_model_path": mujoco_model_path},
            {"use_sim_time": True},
        ],
    )

    # Robot state publisher
    node_robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[{"use_sim_time": True}, robot_description],
    )

    # Controllers to spawn
    controllers = [
        "joint_state_broadcaster",
        "arm_controller",
        #"force_torque_sensor_broadcaster",
        #"gripper_controller",
    ]

    spawner_nodes = [
        Node(
            package="controller_manager",
            executable="spawner",
            arguments=[controller, "-c", "/controller_manager"],
            output="screen",
        )
        for controller in controllers
    ]

    return LaunchDescription(
        [
            node_mujoco_ros2_control,
            node_robot_state_publisher,
            *spawner_nodes,
        ]
    )
