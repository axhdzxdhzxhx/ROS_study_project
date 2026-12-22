from setuptools import find_packages, setup

package_name = 'my_best_robot_simulation_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        
        ('share/' + package_name + '/urdf', [
            'urdf/robot_model.xacro',
            'urdf/inertials.xacro',
            'urdf/materials.xacro',
            'urdf/wheel.xacro',
            'urdf/robot_diff.gazebo',
        ]),

        ('share/' + package_name + '/config', [
            'config/diff_control.yaml',
            'config/ros_gz_bridge.yaml' 
        ]),
        
        ('share/' + package_name + '/worlds',
            ['worlds/world.world']),

        ('share/' + package_name + '/launch',
            ['launch/simulation_control.launch.py']),    

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='best2',
    maintainer_email='faymiracle@mail.ru',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'controller = my_best_robot_simulation_control.control:main',
        ],
    },
)
