from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Turtlesim Simülasyonunu başlat
       Node(
	   package='turtlesim',
	   executable='turtlesim_node',
	   name='sim'
	),
	# Kare Çizen kontrolcüyü başlat
       Node(
	   package='turtlesim_controller',
	   executable='square_node',
	   name='square_controller'
	)

])
