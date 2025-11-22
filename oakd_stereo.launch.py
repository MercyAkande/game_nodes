from launch import LaunchDescription
from launch_ros.actions import ComposableNodeContainer, LoadComposableNodes
from launch_ros.descriptions import ComposableNode
import os

def generate_launch_description():
    config = "/home/ubuntu/game_ws/src/game_nodes/config/oakd_pro.json"

    container = ComposableNodeContainer(
        name='oak_container',
        namespace='',
        package='rclcpp_components',
        executable='component_container',
        composable_node_descriptions=[],
        output='screen'
    )

    load = LoadComposableNodes(
        target_container='oak_container',
        composable_node_descriptions=[
            ComposableNode(
                package='depthai_ros_driver',
                plugin='depthai_ros_driver::Camera',
                name='oak',
                parameters=[{
                    "camera.param_file": config,
                    "camera.enable_imu": False,
                    "camera.enable_rgb": False,
                    "camera.enable_ir": False,
                    "stereo.enable": True,
                    "stereo.enable_depth": True,
                    "stereo.enable_confidence_map": True,
                    "stereo.compute_disparity": False,
                }]
            )
        ]
    )

    return LaunchDescription([container, load])

