from setuptools import find_packages, setup

package_name = 'py_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='giovani',
    maintainer_email='giovani@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'pubclases = py_pubsub.pub:main',
            'subclases = py_pubsub.sub:main',
            'custom_pub = py_pubsub.custom_pub:main',
            'custom_sub = py_pubsub.custom_sub:main',
            'server = py_pubsub.server:main',
            'client = py_pubsub.client:main',
            'robot_sensor_publisher = py_pubsub.robot_sensor_publisher:main',
            'monitor = py_pubsub.robot_monitor:main',
            'state = py_pubsub.robot_state_node:main',
            'robot_mode_server = py_pubsub.robot_mode_server:main',

        ],
    },
)
