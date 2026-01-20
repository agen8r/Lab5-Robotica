from setuptools import setup

package_name = 'turtle_control_ag'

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
    maintainer='agenor',
    maintainer_email='agenorandreaad@gmail.com',
    description='Lab 5 - Controlador de posição turtlesim',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'turtle_control = turtle_control_ag.turtle_control:main',
        ],
    },
)

