from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'xacro_macro_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        
        # Install launch files
        (os.path.join('share', package_name, 'launch'),
        glob('launch/*.py')),
      
	# Install URDF files
	(os.path.join('share', package_name, 'urdf'),
	glob('urdf/*.xacro')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bino',
    maintainer_email='bino@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'obst = xacro_macro_description.lidar_obstacle_detector:main',
        'inst = xacro_macro_description.gray_subscriber:main',
        ],
    },
)
