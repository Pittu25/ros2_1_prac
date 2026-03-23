from setuptools import find_packages, setup

package_name = 'my_py_pkg'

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
    maintainer='pranav',
    maintainer_email='pranav@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'add_two_ints_server = my_py_pkg.add_two_ints_server:main',
            'add_two_ints_client_no_opp = my_py_pkg.add_two_ints_client_no_opp:main',
            'add_two_ints_client = my_py_pkg.add_two_ints_client:main',
            'led_panel = my_py_pkg.led_panel:main',
            'hardware_status_publisher = my_py_pkg.hardware_status_publisher:main',
            'battery = my_py_pkg.battery:main',
            'publisher = my_py_pkg.publisher:main',
            'subscriber = my_py_pkg.subscrbier:main',
            'robot_news_station = my_py_pkg.robot_news_station:main',

        ],
    },
)
