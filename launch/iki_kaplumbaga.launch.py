import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory("launch_py")
    yaml_path = os.path.join(pkg_share, "config", "kaplumbagalar.yaml")

    hiz1_arg = DeclareLaunchArgument("hiz1", default_value="1.5")
    hiz2_arg = DeclareLaunchArgument("hiz2", default_value="2.5")

    kt1_sim = Node(
        package="turtlesim",
        executable="turtlesim_node",
        namespace="kt1",
        name="sim",
    )

    kt2_sim = Node(
        package="turtlesim",
        executable="turtlesim_node",
        namespace="kt2",
        name="sim",
    )

    kt1_daire = Node(
        package="launch_py",
        executable="daire_param",
        namespace="kt1",
        name="daire_param",
        parameters=[
            yaml_path,
            {"hiz": LaunchConfiguration("hiz1")},
        ],
    )

    kt2_daire = Node(
        package="launch_py",
        executable="daire_param",
        namespace="kt2",
        name="daire_param",
        parameters=[
            yaml_path,
            {"hiz": LaunchConfiguration("hiz2")},
        ],
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        kt1_sim,
        kt2_sim,
        kt1_daire,
        kt2_daire,
    ])
