from setuptools import find_packages, setup

package_name = 'week1_actions'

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
    maintainer='vboxuser',
    maintainer_email='vboxuser@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
             'action_server = week1_actions.action_server:main',
             'action_client = week1_actions.action_client:main',
             'tf2_broadcaster = week1_actions.tf2_broadcaster:main',
             'tf2_listener = week1_actions.tf2_listener:main',
        ],
    },
)
