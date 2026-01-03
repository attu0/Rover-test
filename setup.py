from setuptools import find_packages, setup

package_name = 'led_tes'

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
    maintainer='attu',
    maintainer_email='atharvmudse@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'led_tes_node = led_tes.led_serial_node:main',
            'motor_gui_node = led_tes.motor_gui_node:main',
        ],
    },
)
