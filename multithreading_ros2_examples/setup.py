from setuptools import setup
from glob import glob
import os

package_name = 'multithreading_ros2_examples'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tgrip',
    maintainer_email='duckfrost@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'multithreading_movement_server = multithreading_ros2_examples.multithreading_movement_server:main',
            'multithreading_movement_server_parallel = multithreading_ros2_examples.multithreading_movement_server_parallel:main',            
            'multithreading_movement_server_and_calculation_server = multithreading_ros2_examples.multithreading_movement_server_and_calculation_server:main',
            'simple_laser_processor = multithreading_ros2_examples.simple_laser_processor:main',
            'simple_marker_publisher = multithreading_ros2_examples.simple_marker_publisher:main'
            
        ],
    },
)
