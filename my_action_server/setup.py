from setuptools import setup
import os
from glob import glob

package_name = 'my_action_server'

setup(
    name='my_action_server',
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py'))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'my_action_server_exe = my_action_server.my_action_server:main',
            'my_action_server_custom_action_exe = my_action_server.my_action_server_custom_action:main'
        ],
    },
)