from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='firefighting_system',
            executable='model_node',
            name='model_node',
            output='screen'
        ),
        Node(
            package='firefighting_system',
            executable='modelconfidence_node',
            name='modelconfidence_node',
            output='screen'
        ),
        Node(
            package='firefighting_system',
            executable='sensorfusion_node',
            name='sensorfusion_node',
            output='screen'
        ),
        Node(
            package='firefighting_system',
            executable='smokesensor_node',
            name='smokesensor_node',
            output='screen'
        ),
        Node(
            package='firefighting_system',
            executable='suppression_node',
            name='suppression_node',
            output='screen'
        ),
        Node(
            package='firefighting_system',
            executable='statemachine_node',
            name='statemachine_node',
            output='screen'
        ),
    ])
