from setuptools import find_packages, setup

package_name = 'rfc_tools'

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
    maintainer='Satoshi Inoue',
    maintainer_email='inoue.kunkun3104@gmail.com',
    description='various tools for rfc_tsudanuma',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'pub = rfc_tools.main:main',
            'api_requester = rfc_tools.api_requester:main',
            'monitor_robot_state = rfc_tools.monitor_robot_state:main',
            'monitor_battery = rfc_tools.monitor_battery:main',
            'monitor_loco_api_rep = rfc_tools.monitor_loco_api_rep:main',
            'detected_object_filter = rfc_tools.detected_object_filter:main',
            'walk_data_calculator = rfc_tools.walk_data_calculator:main',
        ],
    },
)
