from setuptools import find_packages, setup

package_name = 'drone_comm_lab'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config', ['config/lab.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Saurabh Talekar',
    maintainer_email='talekarsaurabh97@gmail.com',
    description='Software-only ROS 2 communication and QoS lab for S1.06.',
    license='Apache-2.0',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'lab_node = drone_comm_lab.lab_node:main',
        ],
    },
)
