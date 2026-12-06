"""Sürüş: araç odom çerçevesinde hareket eder; tekerler döner, ön tekerler Ackermann ile döner, süspansiyon ivmeyle çalışır.
ros2 launch vaccino_description surus.launch.py            # hazır senaryo (döngü)
ros2 launch vaccino_description surus.launch.py mod:=cmd_vel   # teleop: ros2 run teleop_twist_keyboard teleop_twist_keyboard"""
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    d = get_package_share_directory("vaccino_description")
    urdf = open(os.path.join(d, "urdf", "vaccino.urdf")).read()
    return LaunchDescription([
        DeclareLaunchArgument("mod", default_value="senaryo", description="senaryo | cmd_vel"),
        Node(package="robot_state_publisher", executable="robot_state_publisher", parameters=[{"robot_description": urdf}]),
        Node(package="vaccino_description", executable="surus_dugumu", parameters=[{"mod": LaunchConfiguration("mod")}], output="screen"),
        Node(package="rviz2", executable="rviz2", arguments=["-d", os.path.join(d, "rviz", "vaccino.rviz")]),
    ])
