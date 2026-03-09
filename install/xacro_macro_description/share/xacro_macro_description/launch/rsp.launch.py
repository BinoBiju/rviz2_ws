import os
import xacro
from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    pkg_path = get_package_share_directory('xacro_macro_description')
    xacro_file = os.path.join(pkg_path, 'urdf', 'robot_main.xacro')

    robot_description_config = xacro.process_file(xacro_file)

    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description_config.toxml()
        }],
        output='screen'
    )

    return LaunchDescription([node_robot_state_publisher])

