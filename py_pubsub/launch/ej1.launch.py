from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='py_pubsub',
            namespace='robot_sensor_publisher',
            executable='robot_sensor_publisher',
          
        ),
        Node(
            package='mypkg',
            namespace='robot_monitor',
            executable='robot_monitor',
            
        ),
    ])