import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    teleop_node = Node(
        package="teleop_twist_joy",
        executable="teleop_node",
        name="teleop_twist_joy",
        parameters=[os.path.join(get_package_share_directory("controller"), "config", "joy_teleop.yaml")],
        remappings=[('/cmd_vel', '/diff_drive_controller/cmd_vel_unstamped')]  # ← crucial
    )

    joy_node = Node(
        package="joy",
        executable="joy_node",
        name="joystick",
        parameters=[os.path.join(get_package_share_directory("controller"), "config", "joy_config.yaml")]
    )

    return LaunchDescription([joy_node, teleop_node])