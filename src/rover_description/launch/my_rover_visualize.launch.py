import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

####### DATA INPUT ##########
	xacro_file = 'my_rover.xacro'
	package_description = 'rover_description'
	####### DATA INPUT END ##########

	print("Fetching xacro ==>")

	robot_desc_path = os.path.join(
	get_package_share_directory(package_description),
	'xacro',
	urdf_file
	)

	# Robot State Publisher Node
	robot_state_publisher_node = Node(
	package='robot_state_publisher',
	executable='robot_state_publisher',
	name='robot_state_publisher_node',
	emulate_tty=True,
	parameters=[{
	'use_sim_time': True,
	'robot_description': open(robot_desc_path).read()
	}],
	output='screen'
	)

	return LaunchDescription([
	robot_state_publisher_node
	])
