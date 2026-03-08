from setuptools import setup

package_name = 'mine_robot'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),

        ('share/' + package_name + '/launch', ['launch/mine_robot_launch.py']),

        ('share/' + package_name + '/worlds', ['worlds/mine_environment.world']),

        ('share/' + package_name + '/config', ['config/robot_params.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kishan Sharma',
    maintainer_email='kishan@example.com',
    description='Mine Safety Robot using ROS2',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [

            'navigation_node = mine_robot.navigation_node:main',
            'gas_sensor_node = mine_robot.gas_sensor_node:main',
            'temperature_sensor_node = mine_robot.temperature_sensor_node:main',
            'safety_monitor_node = mine_robot.safety_monitor_node:main',
            'obstacle_avoidance_node = mine_robot.obstacle_avoidance_node:main'

        ],
    },
)